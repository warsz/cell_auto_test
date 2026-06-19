# Cellular Automata Experiments

This project implements a framework for experimenting with the topics discussed in Stephen Wolfram's *A New Kind of Science* (2002). It follows TDD, KISS, and YAGNI principles — new code is only introduced when a new chapter calls for it.

## Setup

Requires Python 3.11+. No third-party dependencies to run; `pytest` is needed for tests only.

```bash
git clone https://github.com/warsz/cell_auto_test.git
cd cell_auto_test

# One-time setup for running tests
python3 -m venv .venv
.venv/bin/pip install pytest
```

## Running

```bash
python3 cli.py --rule 30
python3 cli.py --rule 110 --width 60 --generations 20
python3 cli.py --rule 30 --on "#" --off "."
```

See `python3 cli.py --help` for all options.

## Tests

```bash
.venv/bin/pytest                                                              # full suite
.venv/bin/pytest tests/test_ca.py::test_evolve_rule30_one_step_ground_truth  # single test
```

No venv activation needed — calling `.venv/bin/pytest` directly is sufficient.

## Project structure

| File/Directory | Purpose |
|---|---|
| `ca.py` | Core module — `Rule` class and `evolve()` function |
| `cli.py` | Command-line interface |
| `tests/test_ca.py` | TDD tests derived from the spec |
| `specs/plan_elementary_ca.md` | Domain plan — rule encoding, boundary conditions, ground truth |
| `.claude/skills/ca-domain.yaml` | SDD skill — domain knowledge for Claude Code sessions |
