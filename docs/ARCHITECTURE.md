# Architecture

## Flow

Bug report and repository -> ingest -> search -> agent -> checks -> answer

This is the planned flow. So far only the settings and the answer format have code.

## Folders

| Path | Holds | Stage |
|---|---|---|
| `src/bugfinder/config.py` | Settings from environment variables | 0 (done) |
| `src/bugfinder/schemas.py` | Answer format: path, symbol, lines, reason, confidence | 0 (done) |
| `src/bugfinder/ingest/` | Clone, checkout, parse | 1 |
| `src/bugfinder/search/` | BM25, vectors, fusion, rerank | 0 (BM25), 1 |
| `src/bugfinder/llm/` | Model providers | 2 |
| `src/bugfinder/agent/` | LangGraph agent, tools, prompts | 2 |
| `src/bugfinder/guardrails/` | Checks and limits | 2 |
| `src/bugfinder/observability/` | Logs, traces, latency, cost | 2 |
| `src/bugfinder/api/` | FastAPI app | 3 |
| `src/bugfinder/mcp_server/` | MCP server | 5 |
| `evals/` | Data loaders, metrics, runners | 0 onwards |
| `training/` | Training data and model training | 4 |
| `configs/` | Settings files for runs | 0 onwards |
| `tests/` | Unit tests, integration tests, sample repo | all |
| `data/` | Downloads and indexes, not in git | all |
