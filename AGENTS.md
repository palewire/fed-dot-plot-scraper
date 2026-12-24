# Agent Guide

This repository scrapes the Federal Reserve's "dot plot" projections and
commits the result. It is a script repository, not a library: nothing is built
or published to PyPI.

## Repository Structure

- `src/scrape.py`: The scraper. `python -m src.scrape` prints a CSV to stdout.
- `src/utils.py`: Small helpers for the scraper.
- `data/`: Scraped output, written only by the scheduled workflow.
- `tests/`: Offline tests. Tests must never call the Federal Reserve website.
- `.github/workflows/scrape.yaml`: The daily scrape (see below).
- `.github/workflows/continuous-deployment.yaml`: Checks and tests on every push.
- `pyproject.toml` and `uv.lock`: Dependencies and tool settings for development.
- `Pipfile` and `Pipfile.lock`: Still used by the scheduled scrape (see below).

## Protected: the scheduled scrape

`scrape.yaml` runs daily at 06:00 UTC and on manual dispatch. It runs the
scraper, commits `data/dotplot.csv` and `data/timestamp.txt` to `main`, and
uploads `data/` to biglocalnews.org using the `BLN_API_TOKEN` and
`BLN_PROJECT_ID` secrets.

- Do not change its schedule, secrets, output files, or what it does without a
  person's explicit approval.
- Never dispatch it. Never edit files in `data/` by hand.
- It installs from the `Pipfile`, not `uv.lock`. If you change the scraper's
  dependencies, update both until the workflow moves to uv, and ask first.
- Merging to `main` does not run the scrape, but the next scheduled run uses
  whatever is on `main`.

## Development Workflow

```sh
make bootstrap   # install locked dependencies
make check       # Ruff, ty, Deptry, Zizmor, suppression inventory
make verify      # check plus tests
make scrape      # print the CSV to the terminal (calls the live site; writes nothing)
```

Use `make fix` or `make format` only when changes to source files are intended.

### Lint and type suppressions

`make check` runs `scripts/check_suppression_inventory.py`, which fails when a
`# noqa`, `# ty: ignore[...]` or `# type: ignore` comment is added or removed
without updating `scripts/suppression_baseline.json`. Prefer a per-file ignore
in `pyproject.toml` with a reason. Never add a suppression just to pass a check.

### Missing `.env` file

The `make` targets add `--no-env-file` when the file uv would read is missing.
Never create or copy a `.env` just to silence an error, and never print one.

### Agent skills

Skills live in `.github/skills/<name>/SKILL.md`. `make link-skills` (part of
`make bootstrap`) links `.claude/skills` to that folder.

## Worktrees and Parallel Agents

Start from the remote copy of `main`:

```sh
git fetch origin main
git worktree add -b my-branch ../fed-dot-plot-scraper-my-branch origin/main
cd ../fed-dot-plot-scraper-my-branch
make bootstrap
```

Never branch from local `main`: the scrape bot pushes to it every day, so a
local copy goes stale fast. Edit only your own worktree, never use `git stash`,
and remove the worktree after the pull request merges (`make prune-worktrees`).

## Change Guidelines

- Write Google-style docstrings for every function, including private ones, with
  `Args`, `Returns`, and `Examples`.
- Add offline tests under `tests/` when logic changes. Mock web requests.
- Do not commit `.env` files, credentials, or generated output.
