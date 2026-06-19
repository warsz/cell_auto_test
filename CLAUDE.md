# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install pytest
```

## Commands

```bash
# Run all tests
.venv/bin/pytest

# Run a single test
.venv/bin/pytest tests/test_ca.py::test_evolve_rule30_one_step_ground_truth

# Run the automaton
python3 cli.py --rule 30
python3 cli.py --rule 110 --width 60 --generations 20
python3 cli.py --rule 30 --on "#" --off "."
```

## Architecture

The project follows **SDD → TDD → implementation** order:
1. `specs/elementary_ca.md` — plain-language specification, written first
2. `tests/test_ca.py` — tests derived directly from the spec, written before implementation
3. `ca.py` — implementation that satisfies the tests

### Core module: `ca.py`

Two public names:

- `Rule(number)` — validates 0–255, builds an 8-entry lookup table. Callable as `rule(left, center, right) → int`.
- `evolve(cells, rule, steps) → list[list[int]]` — pure function, wrapping boundary, returns `steps` new generations (seed not included).

### CLI: `cli.py`

Thin wrapper over `ca.py`. Takes `--rule`, `--width`, `--generations`, `--on`, `--off`. Prints ASCII to stdout.

## Skills

Project skills live in `.claude/skills/` — load these for domain context:

| Skill | When to use |
|-------|-------------|
| `ca-domain` | Rule encoding, known rules, API contract, experiment conventions |

Common skills from `~/.claude/skills/common/` that apply: `tdd-workflow`, `github-workflow`, `sdd-context`.

## Scope (YAGNI)

Currently: 1D elementary automata only. 2D and visualisation beyond terminal ASCII are not yet in scope.
