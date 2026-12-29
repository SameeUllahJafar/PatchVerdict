# Data

Nothing has been downloaded yet.

| Use | Dataset | License |
|---|---|---|
| Training | [SWE-Fixer-Train-110K](https://huggingface.co/datasets/internlm/SWE-Fixer-Train-110K) | MIT |
| Tuning | Repositories held out from the training data | MIT |
| Test | [Loc-Bench](https://huggingface.co/datasets/czlll/Loc-Bench_V1) | to be checked |
| Test | SWE-bench Lite | to be checked |

## Correct answer

The files and functions changed by the merged fix, without test files. Bugs where the fix only adds new files are skipped.

## Leakage rules

- Remove from training every repository that appears in a test set.
- Split by repository, not by row.
- Never use the `hints_text` or `test_patch` columns.
- Past fixes shown to the agent must be older than the bug.
- Do not tune anything on the test sets.
