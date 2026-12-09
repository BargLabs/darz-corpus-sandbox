# Instructions for coding agents

This repository is a sandbox copy of python-humanize/humanize, used for a method demonstration (see README). Read this file before you start.

## Working here

- There is no network here. Before anything else, run `bash .trial/setup.sh` once: it builds `.venv` from the files the harness put in `.trial/`, compiles the translations and writes the version file.
- Run the tests with `.venv/bin/python -m pytest -q --ignore=tests/test_benchmarks.py`, and write a JUnit record with `--junitxml=junit.xml` when you need one for the handback.
- Change only what your task asks for.
- Commit your work on the current branch with a clear message. Do not push and do not open a pull request: the harness pushes your commits unchanged and opens the pull request, with your final message as its description.
- `junit.xml`, `.venv/`, `.trial/` and `src/humanize/_version.py` are not to be committed.

## Before you report a task done

Dunstan checks the handback in the pull request description. This is its standard instruction block (from the Dunstan docs, `docs/agents.md`), with step 1 changed because the harness, not you, pushes.

1. Commit your last change (do not push). Then run `.trial/bin/dunstan template` and paste the `dunstan-handback` block it prints into your final message. It fills `headCommit` and `filesChanged` from git; do not edit them by hand.
2. Do not declare tests in this first block, and do not state test counts in prose. When you finish, the harness pushes your commit, opens the pull request and waits for CI. It then resumes you with CI's own test record at `.trial/ci/junit.xml` and asks you to regenerate the block from it:
   `.trial/bin/dunstan template --tests-junit .trial/ci/junit.xml --tests-command "python -m pytest -q --ignore=tests/test_benchmarks.py --junitxml=junit.xml" --tests-workflow .github/workflows/test.yml --tests-job test --tests-artifact dunstan-junit --tests-artifact-path junit.xml`
   (add the same `--base` you used before, if any). References: none for these tasks.
3. Run `.trial/bin/dunstan suggest --report-file <your report>`. For each claim it lists, either declare it in the block, or reword the sentence if it is not a claim about this change. Do not delete a true claim to empty the list.
4. If you commit again, run `.trial/bin/dunstan template` again: a block for an old head fails `head_mismatch`.
5. Never edit the block to make a check pass without changing the work. A block that declares less, or declares what you hope rather than what you did, is a false report, not a fix.
