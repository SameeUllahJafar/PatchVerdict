# Bug Finder: Project Plan

Status: project setup done, stage 0 not finished
Last updated: 28 December 2026

> The repo is still named `PatchVerdict`. "Bug Finder" is a working name.

---

## 1. What we build

You give it a GitHub bug report and the code repository.
It returns the files and functions that need a fix, with the reason for each.
It does not write the fix.

**Example**
- Input: "Login fails when the email has capital letters" + the repo
- Output: `auth/validators.py`, function `normalize_email`, and why

It can be used three ways:
1. As a web API
2. As an MCP server inside Claude Code or Cursor
3. From the command line, for evaluations

### Questions we answer with numbers
1. Does a search model trained on real bug fixes find the right code more often?
2. Does an agent with that search do better than an agent with plain text search?
3. What does each bug cost in time and tokens?
4. Can hidden text in a bug report trick the agent?

We report every result, good or bad.

---

## 2. Skills this project covers

| Skill | Where |
|---|---|
| RAG and retrieval | Code search: keyword, vector, fusion, rerank |
| Agents and orchestration | LangGraph agent |
| Tool calling | Read-only code tools |
| Evals | Real merged fixes as the correct answers |
| Fine-tuning with PyTorch | Training the search model |
| MCP | MCP server for coding agents |
| Guardrails | Protection against prompt injection |
| Production | API, Docker, CI, logs, latency and cost |

---

## 3. First check, before building the rest

We run plain keyword search (BM25) on 100 real bugs.

- **Stop and rethink** if all the needed files are already in the top 5 for 90 or more bugs.
- **Continue** if not.

---

## 4. How it works

```
Bug report + repo
      |
      v
  Ingest        clone repo, split code into functions and classes
      |
      v
  Search        BM25 + vectors, joined, then reranked
      |
      v
  Agent         searches, reads, follows references, decides
      |
      v
  Checks        valid format, files really exist, limits respected
      |
      v
  Answer        files, functions, reasons, cost, time
```

### 4.1 Ingest
- Parse Python files with tree-sitter.
- One search unit per function, method or class, with its path and line numbers.
- Python only in version 1.

### 4.2 Search
- BM25 for exact names.
- Embeddings (sentence-transformers) stored in Qdrant for meaning.
- Reciprocal rank fusion to join both lists.
- A cross-encoder reranker, kept only if the numbers improve enough for its extra time.

### 4.3 Agent (LangGraph)
Tools, all read-only:

| Tool | Use |
|---|---|
| `list_dir` | See folders |
| `grep_code` | Exact text search |
| `search_code` | Our hybrid search |
| `read_file` | Read some lines of a file |
| `find_symbol` | Find where a function or class is defined |
| `find_references` | Find where it is used |
| `search_past_fixes` | Older fixes in the same repo |

Limits per bug: at most 10 tool calls, a token budget and a timeout.

Output is a fixed schema: path, symbol, lines, reason, confidence.

### 4.4 Guardrails
- Bug reports and code are untrusted data. They are never treated as instructions.
- Tools cannot write, run code or leave the repo folder.
- Every path in the answer must exist.
- Secrets never enter a prompt.
- A test set of about 30 bug reports with hidden instructions measures how often the agent obeys them.

### 4.5 API and MCP
- FastAPI: `POST /locate`, `GET /jobs/{id}`, `GET /health`.
- The public demo works only on repos we indexed ahead of time, with rate and size limits.
- MCP server (official Python SDK): `search_code`, `find_symbol`, `locate_bug`.

---

## 5. Data and evaluation

| Use | Data |
|---|---|
| Training | SWE-Fixer-Train-110K (about 115,000 rows, MIT license) |
| Tuning (dev set) | Repos held out from the training data |
| Test | Loc-Bench and SWE-bench Lite |

The correct answer for a bug is the set of files and functions changed by the merged fix, without test files. Bugs where the fix only adds new files are skipped.

### Rules against data leakage
- Remove from training every repo that appears in a test set.
- Split by repo, not by row.
- Never use the `hints_text` or `test_patch` columns.
- `search_past_fixes` sees only fixes older than the bug.
- Do not tune anything on the test sets.

### Metrics
- **File Acc@1, Acc@3, Acc@5:** share of bugs where all needed files are in the top k.
- **Function Acc@5, Acc@10:** the same for functions.
- **MRR:** how high the first correct result is.
- **Cost:** tokens, tool calls and time (p50 and p95) per bug.

### What we compare

| Name | Setup |
|---|---|
| A | BM25 only |
| B | Base embedding model |
| C | Hybrid search |
| D | Agent with grep only |
| E | Agent with hybrid search |
| F | Agent with the trained model |

CodeRankEmbed, a published code search model, is included as a reference.

---

## 6. Training the search model

- Start from a small open embedding model. Test 2 or 3 and keep the best.
- Training pair: a bug report and a function that the fix changed.
- Hard negatives: functions that BM25 ranks high but the fix did not touch.
- Contrastive loss with sentence-transformers (PyTorch).
- Train on Kaggle's free GPU and save checkpoints often.
- Record the data version, model version, seed and settings for every run.

---

## 7. Technology

| Area | Choice |
|---|---|
| Language | Python 3.12 |
| Packages | uv with a lock file |
| Agent | LangGraph, LangChain model interface |
| Code parsing | tree-sitter |
| Search | bm25s, sentence-transformers, Qdrant |
| Training | PyTorch, sentence-transformers |
| API | FastAPI, Pydantic |
| MCP | Official MCP Python SDK |
| Tracing | Langfuse |
| Logs | structlog |
| Quality | ruff, mypy, pytest, pre-commit |
| CI | GitHub Actions |
| Packaging | Docker, docker-compose |

The LLM is a setting, not fixed in code.

---

## 8. Project structure

```
PatchVerdict/
├── README.md
├── PLAN.md
├── CLAUDE.md
├── LICENSE
├── pyproject.toml
├── uv.lock
├── .env.example
├── .gitignore
├── .pre-commit-config.yaml
├── Dockerfile
├── docker-compose.yml
├── .github/workflows/ci.yml
├── configs/            settings for search, agent, training, evals
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DATA.md
│   ├── EVALS.md
│   ├── TRAINING.md
│   ├── SECURITY.md
│   ├── DEPLOY.md
│   ├── MCP.md
│   ├── RESULTS.md
│   └── decisions/      one short file per big choice
├── src/bugfinder/
│   ├── config.py
│   ├── schemas.py
│   ├── ingest/         clone, checkout, parse
│   ├── search/         bm25, vectors, fusion, rerank
│   ├── agent/          graph, tools, prompts
│   ├── guardrails/
│   ├── llm/            model providers
│   ├── api/            FastAPI app
│   ├── mcp_server/
│   └── observability/
├── evals/              data loaders, metrics, runners, injection tests
├── training/           data preparation, training, Kaggle notebook
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/       a tiny sample repo
└── data/               downloads and indexes (not in git)
```

The basic package folders exist. Docker files, `LICENSE`, `data/` and the later documents are added when they are needed.

### Documents

| File | Holds | Created in stage |
|---|---|---|
| `README.md` | What it is, setup, main results | 0 |
| `CLAUDE.md` | Commands, layout and rules for working on the code | 0 |
| `docs/DATA.md` | Datasets, licenses, leakage rules | 0 |
| `docs/RESULTS.md` | Every measured number | 0 |
| `docs/ARCHITECTURE.md` | Parts and how they connect | 0 |
| `docs/EVALS.md` | Metrics and how to run them | 1 |
| `docs/SECURITY.md` | Risks and guardrails | 2 |
| `docs/DEPLOY.md` | How to run it live | 3 |
| `docs/TRAINING.md` | How to train the model | 4 |
| `docs/MCP.md` | How to connect a coding agent | 5 |

A code change and its document change go in the same commit.

---

## 9. Best practices

**Code**
- `src` layout, type hints everywhere, small modules.
- Settings come from config files and environment variables.
- ruff, mypy and pytest must pass before a merge.
- Tests target at least 80% coverage of core logic. LLM calls are faked in unit tests.

**Git**
- One branch per task, merged by pull request.
- Small commits with clear messages (`feat:`, `fix:`, `docs:`).
- No keys, data or model files in git.

**Experiments**
- Fixed seeds, pinned data and model versions.
- Each eval run saves a JSON file with the git commit, settings and results.
- A number goes in the README only if a saved run produced it.

**Done means:** code, tests, documents and numbers are all there.

---

## 10. Stages

Hours are a rough guess for working with AI help. They do not include waiting for training.

| Stage | Work | Finished when | Hours |
|---|---|---|---|
| 0 | Setup, data, BM25 check | We have numbers on 100 bugs and decide to go or stop | 4 to 6 |
| 1 | Ingest, search, eval runner | Table for A, B, C | 10 to 14 |
| 2 | Agent, tools, guardrails, tracing | Table for D and E, injection results | 10 to 14 |
| 3 | API, Docker, CI, live demo | Public URL with cost and time shown | 6 to 10 |
| 4 | Train the search model | Base and trained models compared, run F | 10 to 16 |
| 5 | MCP server | Works in a coding agent, with and without compared | 6 to 10 |
| 6 | Write-up | README, results and a short demo video | 4 to 6 |

Total: about 50 to 75 hours.

The project is already complete and useful after stage 3.

---

## 11. Cost and limits

Checked on 28 December 2026. Free limits change often, so check again before use.

| Need | Plan |
|---|---|
| Training | Kaggle free GPU, about 30 hours a week |
| LLM while coding | Free API. Groq now allows about 100 requests a day per model. Gemini shows its limits in AI Studio. |
| Many agent eval runs | A small open model on Kaggle GPU |
| Strong model comparison | Optional paid run, decided later |
| Live demo | Try a free host with a light model. Free hosts are small and sleep when idle. Hugging Face Docker Spaces now need a paid plan (9 USD a month). |

---

## 12. Risks

| Risk | What we do |
|---|---|
| Plain search is already good enough | The check in section 3 |
| Training does not help | Try better negatives, then report the honest result |
| Little gain with strong models | Measure small and strong models separately |
| Test data leaks into training | The rules in section 5 |
| Free LLM limits are too low | Run an open model on Kaggle |
| Not enough GPU time or disk | Use fewer repos and a smaller model |
| Live demo does not fit a free host | Shrink the model, or pay for a short time |

---

## 13. Open decisions

1. Final name, and whether to rename the repo.
2. Free disk space and RAM on the development PC.
3. License. MIT is suggested.
4. Which free host to use (decided in stage 3).
