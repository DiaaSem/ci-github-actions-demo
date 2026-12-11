# CI with GitHub Actions Demo

This repository demonstrates Continuous Integration (CI), unit testing, cron scheduling, and matrix builds using GitHub Actions.

## Project Structure

- `main.py` — Simple Python function tested by unit tests.
- `test_main.py` — Unit tests written with Python's built-in `unittest` framework.
- `.github/workflows/ci.yml` — Runs CI tests across Python versions on pushes to `main`.
- `.github/workflows/cron-schedule.yml` — Runs a scheduled workflow daily at `00:00` UTC (`0 0 * * *`).
- `README.md` — Documentation of the repository workflows, tasks, and notes.

## Workflows & Tasks

### Task 1 & Task 2 — CI Pipeline and Unit Tests
- Triggered automatically on `push` to the `main` branch.
- Checks out the repository code (`actions/checkout@v3`), sets up Python via `actions/setup-python@v4`, installs dependencies (if `requirements.txt` exists), and runs `unittest` tests.

### Task 3 — Cron Scheduling
- Defined in `.github/workflows/cron-schedule.yml`.
- Scheduled to run daily at midnight UTC using cron expression `0 0 * * *` and prints `Scheduled build completed successfully!` in the logs.

### Task 4 — Matrix Builds & Python Version Note
- Uses `strategy.matrix` to run tests across multiple Python versions.
- Note: Older Python versions (`3.7`, `3.8`, `3.9`) have reached end-of-life (EOL) and are not available on the current `ubuntu-latest` (`Ubuntu 26.04`) runner image, while supported versions (`3.10`, `3.11`, `3.12`) run and pass the test suite.
## Bonus Task — Self-Hosted Runner

- Configured a self-hosted runner (`DESKTOP-AMELR8V`, Linux x64) under **Settings > Actions > Runners**.
- Downloaded and extracted the runner package, configured it with `./config.sh`, and started it with `./run.sh`.
- Added `.github/workflows/self-hosted.yml` using `runs-on: self-hosted` and verified successful workflow execution in **Actions**.
