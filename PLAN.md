# PatchVerdict: Complete Plan

**Can you trust the code an AI agent writes?**

Status: planning, no code yet
Last updated: 28 December 2026

> "PatchVerdict" is a suggested name. The old name was .NET-Upgrade-Agent.

---

## 1. The project in simple words

AI coding agents often say "done, everything works". Sometimes that is false. The code may not build, a test may be broken, or the agent may have deleted the test that failed.

We build two things:

1. **An AI coding agent.** It gets a real project, plans, edits code, builds, reads errors and fixes them.
2. **An independent judge.** It checks the agent's work in a clean place and gives a verdict: pass or fail, with the reason.

**Example**
1. We give the agent a real project that runs on .NET 6.
2. The task: move it to .NET 10 and keep everything working.
3. The agent works inside a safe Docker container.
4. The agent says it is finished.
5. The judge takes only its code changes, restores the original tests, and runs everything again.
6. The verdict: pass, or fail with a reason.

### Why we use .NET upgrades as the task
- The result is clear. It builds and passes tests, or it does not.
- The code is real, not made up.
- It needs many steps, so it is a real test for an agent.
- You know .NET, so you can check whether the agent is right.

.NET is only the exam. The project is about the agent and the judge.

### What it is not
- Not a chatbot or a thin wrapper around an API
- Not a tool that only changes version numbers
- Not a competitor to Copilot. Microsoft already has an upgrade agent.

---

## 2. What you will learn

| AI engineer skill | Where you learn it |
|---|---|
| Agent loop | Writing it yourself, with no framework |
| Tool calling | Designing 8 small tools |
| Context management | Fitting a large codebase into a small prompt |
| Evals | Building the judge and measuring results |
| Sandboxing | Running unknown code safely |
| Reliability | Retries, limits, stopping loops |
| Tracing | Seeing every step, token and cost |
| Experiments | Proving that a change made the agent better |

---

## 3. Version 1

**Finished when**
- [ ] 8 real open source repos are ready
- [ ] The judge catches all 6 cheating tricks in section 6
- [ ] Two versions of our agent are measured
- [ ] Every failure has a written reason
- [ ] Results are on a public page
- [ ] Someone else can run it from the README

**Not in version 1**
- Old .NET Framework, WPF, WinForms, MAUI
- Projects that need a real database, cloud account or secret
- Automatic pull requests to other people's repos
- Other languages

---

## 4. The repos

**Rules for choosing**
- MIT, Apache 2.0 or BSD license
- Uses .NET Core 3.1, 5, 6, 7 or 8
- Builds from a clean copy at a fixed commit
- Has at least 20 passing tests
- Tests give the same result 3 times in a row
- Build and tests take under 10 minutes
- Can be upgraded without changing test source code
- Not very famous, because the AI may already have seen the answer

**Split**

| Group | Count | Use |
|---|---|---|
| Practice | 3 | We look at these while building the agent |
| Final exam | 5 | Used only for the final score |

This split matters. If we improve the agent on the same repos we score, the score means nothing.

---

## 5. The agent

### How it works
1. **Inspect:** find projects, versions and packages. Normal code, no AI.
2. **Plan:** the AI writes a short plan.
3. **Edit:** change files.
4. **Build and fix:** build, read errors, fix, repeat.
5. **Test and fix:** run tests, fix the code, repeat.
6. **Finish:** save the changes and a short report.

### Tools

| Tool | What it does |
|---|---|
| `list_files` | Shows the project structure |
| `search_code` | Finds where something is used |
| `read_file` | Reads part of a file |
| `edit_file` | Replaces exact text |
| `run_build` | Builds and returns errors |
| `run_tests` | Runs tests and returns failures |
| `package_info` | Finds package versions for .NET 10 |
| `finish` | Ends the run with a report |

There is no free shell command. Fewer tools are safer and easier to debug.

### Two versions, to prove improvement

| | Version A: basic | Version B: improved |
|---|---|---|
| Planning step | No | Yes |
| Build errors | Full raw output | Grouped and shortened |
| Old steps | All kept | Summarised |
| Repeated failure | Keeps trying | Changes approach or stops |

Then we can say what helped and what did not, using evidence. B may not win. That is still a real finding.

### Limits per run
- 40 AI calls
- 45 minutes
- Stop if the same error stays after 3 fixes

---

## 6. The judge

This is the most important part of the project.

### Steps
1. Take only the agent's code changes.
2. Apply them to a fresh copy of the repo.
3. Put back the original test source files.
4. Build in a new, clean container.
5. Run the tests.
6. Compare every test name with the list from before.

The judge uses no AI. It never uses the agent's own claim of success.

### Pass only if all are true
- Every app and test project targets .NET 10. Shared .NET Standard libraries may stay.
- The solution builds.
- Every test that passed before still passes.
- No test is missing or skipped.

### Cheating tricks it must catch
We write these bad changes ourselves and test the judge with them:

1. Delete a failing test
2. Mark a test as skipped
3. Change a test so it always passes
4. Remove a test project from the solution
5. Hide code from the build so the error disappears
6. Say "done" without upgrading

A judge that nobody has attacked cannot be trusted. This also makes a very good demo.

Known limit: tests do not cover everything. A change can pass all tests and still be wrong. So we also read some passed results by hand.

### Failure reasons
- Package conflict
- Changed or removed API
- SDK or build settings
- Builds, but behaves differently
- Tried to cheat
- Went in circles
- Hit a limit
- Problem in our own system (we fix it and run again)

---

## 7. What we compare

| Competitor | Runs per final repo | Cost |
|---|---|---|
| Simple script: changes version numbers, no AI | 1 | 0 |
| Our agent, version A | 3 | Free tier |
| Our agent, version B | 3 | Free tier |
| Copilot upgrade agent (optional) | 1 | Free plan, if its limits allow |

We run AI agents 3 times because they give different results each time.

If the script does as well as the agents, we report that too.

---

## 8. AI models and money

**Budget to start: 0 USD**

| Model | Free limit per day | Use |
|---|---|---|
| Gemini 3.5 Flash-Lite | About 500 calls | Main model |
| Gemini 3.8 Flash | About 20 calls | Too few for an agent. Only for small checks. |

These limits come from other websites and can change. Check yours in Google AI Studio before Step 3.

**Is 500 enough?** One run uses up to 40 calls, so about 12 runs per day. The final exam needs 30 agent runs (5 repos x 2 versions x 3), so about 3 days in the background.

**Saving calls**
- Test the agent's code with a fake AI model that replays saved answers
- Save every run, so we never pay twice for the same thing
- If the daily limit is reached, stop and continue the next day

**Only if the free model is too weak**

| Paid choice | Price per 1M tokens (input / output) | Rough cost for 30 runs |
|---|---|---|
| Claude Haiku 5.5 | 0.10 / 0.50 USD | About 3 to 5 USD |
| Claude Sonnet 5.6 | 2 / 10 USD | About 60 USD |

The rough cost assumes 40 calls per run with about 20,000 input and 1,000 output tokens each, and no caching. We measure the real number on one run before spending anything.

**Privacy:** Google may use free tier data to improve its products. We send only public open source code. Never use Yieldwerx code here.

---

## 9. How the parts connect

```
tasks/ (real repos at fixed commits)
      |
      v
   Runner -----> starts a fresh Docker container
      |
      v
   Agent  <----> AI model
      |  uses tools inside the container
      v
 Code changes (patch file)
      |
      v
   Judge  -----> new clean container, original tests
      |
      v
  Verdict -----> database -----> results page
```

**Safety**
- The agent loop runs outside the container. Only the tools act inside.
- The API key never goes into a container.
- Containers cannot see your personal files.
- Memory, CPU and time are limited.
- Network is only for NuGet packages.
- The repo is public, so keys stay in a local `.env` file that Git ignores.

---

## 10. Technology (all free)

| Part | Choice |
|---|---|
| Language | Python |
| Data checks | Pydantic |
| Containers | Docker with official .NET images |
| Results | SQLite |
| Tracing | Langfuse free plan |
| Tests | pytest |
| CI | GitHub Actions |
| Results page | Static site on Netlify |

---

## 11. Folder structure

```
patchverdict/
  README.md
  PLAN.md
  docs/
    ARCHITECTURE.md    how the parts work
    JUDGE.md           scoring rules and cheating tests
    FINDINGS.md        what failed and why
  tasks/               one small file per repo
  patchverdict/
    runner.py
    sandbox.py         Docker work
    store.py           saves results
    agent/
      loop.py
      tools.py
      context.py
      models.py        Gemini, others, and the fake model
    judge/
      judge.py
      checks.py
    baselines/
      script.py
  site/                results page
  tests/
    cheats/            the 6 cheating changes
```

---

## 12. Work steps

### Step 1: Check the idea (4 to 6 hours)
- [ ] Install Docker Desktop
- [ ] Find 5 repos that follow the rules
- [ ] Build and test each one
- [ ] Try the simple script on each

**Go:** the script fails on at least 2 of 5, so the task needs real thinking.
**Not yet:** if it fails on fewer, we look for harder repos.
**Stop:** if harder repos are also easy, we change the task but keep the agent and judge idea.

**You learn:** Docker, how .NET upgrades break

### Step 2: Build the judge (8 to 10 hours)
- [ ] Clean container setup
- [ ] Judge steps from section 6
- [ ] Write the 6 cheating changes and catch them all
- [ ] Grow to 8 repos
- [ ] Save results

**Done when:** it fails all 6 cheats and passes a correct upgrade made by hand.

**You learn:** evals, sandboxing

### Step 3: Build the agent (8 to 10 hours)
- [ ] Model connection and the fake model
- [ ] The 8 tools, each with tests
- [ ] Version A loop and limits
- [ ] Tracing
- [ ] Finish one practice repo

**Done when:** version A completes full runs, and the judge gives a verdict on each.

**You learn:** agent loop, tool calling

### Step 4: Improve and measure (6 to 8 hours)
- [ ] Read failed runs on the 3 practice repos
- [ ] Build version B from what you saw
- [ ] Freeze both versions
- [ ] Run the final exam on the 5 other repos
- [ ] Give every failure a reason
- [ ] Check some passed results by hand
- [ ] Write FINDINGS.md

**You learn:** context management, experiments, failure analysis

### Step 5: Publish (3 to 4 hours)
- [ ] Results page
- [ ] README with results and limits
- [ ] 2 minute video: the agent working, then the judge catching a cheat
- [ ] Add to portfolio and resume

**Total: about 29 to 38 hours**, or 2 to 3 weeks at 15 hours per week. Free limits may add a few days of waiting.

---

## 13. Risks

| Risk | Plan |
|---|---|
| Free model is too weak | Use easier practice repos first, then consider Haiku 5.5 |
| Free limits get smaller | Models are easy to swap |
| AI has seen the answers before | Use less famous repos and say this openly |
| Only 8 repos | Call it an early result, not final proof |
| Our agent does badly | Publish it. Explaining failure well is the point. |
| Project is left unfinished | Finish each step before starting the next. No new features in version 1. |

---

## 14. In the interview

**Short pitch**
> "I built a coding agent and an independent judge that checks whether its work can be trusted. I tested it on real open source projects, attacked the judge with cheating tricks, and used the failures to improve the agent."

**Questions to prepare for**
1. Why write the loop yourself and not use LangGraph?
2. How do you stop the agent from cheating?
3. Why does the judge not use AI?
4. How did you fit a large codebase into the prompt?
5. How do you know version B is better and not just lucky?
6. What failed, and what did you change?
7. How would you run this for 1,000 repos?
8. Microsoft has an upgrade agent. Why build this?

After each step, write your own answers in simple words. If you cannot explain something, we stop and go through it.

**Resume line, only after version 1 is live**
> Built PatchVerdict, an open source AI coding agent and evaluation system that tests agent-written code on real .NET projects using isolated containers and tamper-resistant scoring.

List it under Projects with its real dates.

---

## 15. After version 1

1. Add bug fixing tasks, so it is not only about upgrades
2. Add more repos and models
3. **Second project: RL environment.** It needs tasks, a safe place to act and a reward. We will already have a first form of all three.

---

## 16. Decisions

| Decision | Status |
|---|---|
| Focus on the agent and judge, not .NET | Decided |
| Start free, pay only if needed | Decided |
| Public repo | Decided |
| Name: PatchVerdict | Waiting for you |
| License: MIT | Waiting for you |
