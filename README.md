# Bug Finder

Give it a GitHub bug report and the code repository. It returns the files and functions that likely need a fix, with a reason for each. It does not write the fix.

"Bug Finder" is a working name. The repository is called `PatchVerdict`.

**Status:** project setup. No search or agent yet, so no results yet.

## Setup

You need [uv](https://docs.astral.sh/uv/getting-started/installation/) and git. uv installs Python 3.12 if you do not have it.

```bash
uv sync
uv run pre-commit install
```

Copy `.env.example` to `.env` when you need an LLM key.

## Checks

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
```

GitHub Actions runs the same checks on every pull request.

## Documents

| File | Holds |
|---|---|
| [PLAN.md](PLAN.md) | What we build, how, and in which order |
| [CLAUDE.md](CLAUDE.md) | Rules for working on the code |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Folders and how the parts connect |
| [docs/DATA.md](docs/DATA.md) | Datasets and leakage rules |
| [docs/RESULTS.md](docs/RESULTS.md) | Measured numbers |

## License

[MIT](LICENSE)
