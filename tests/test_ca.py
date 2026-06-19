"""
Tests derived from specs/elementary_ca.md.
Written before ca.py — these define what the implementation must satisfy.
"""
import pytest
from ca import Rule, evolve


# --- Rule encoding (spec: "Rule encoding" section) ---

def test_rule30_lookup_table():
    rule = Rule(30)
    # Rule 30 binary: 00011110
    # bit i of 30 is the output for pattern i
    expected = {0: 0, 1: 1, 2: 1, 3: 1, 4: 1, 5: 0, 6: 0, 7: 0}
    for pattern, output in expected.items():
        left, center, right = (pattern >> 2) & 1, (pattern >> 1) & 1, pattern & 1
        assert rule(left, center, right) == output, f"pattern {pattern:03b} failed"


def test_rule_rejects_out_of_range():
    with pytest.raises(ValueError):
        Rule(-1)
    with pytest.raises(ValueError):
        Rule(256)


def test_rule_accepts_boundary_values():
    Rule(0)
    Rule(255)


# --- Evolution (spec: "Evolution" and "Boundary condition" sections) ---

def test_evolve_rule30_one_step_ground_truth():
    # Ground truth from spec: width-7 seed [0,0,0,1,0,0,0] → [0,0,1,1,1,0,0]
    seed = [0, 0, 0, 1, 0, 0, 0]
    generations = evolve(seed, Rule(30), steps=1)
    assert generations[0] == [0, 0, 1, 1, 1, 0, 0]


def test_evolve_returns_exactly_steps_generations():
    seed = [0, 0, 1, 0, 0]
    for n in [0, 1, 5, 10]:
        assert len(evolve(seed, Rule(30), steps=n)) == n


def test_evolve_zero_steps_returns_empty():
    seed = [0, 1, 0]
    assert evolve(seed, Rule(30), steps=0) == []


def test_evolve_wrapping_boundary():
    # Live cell at index 0; its left neighbour is the last cell (index N-1)
    # Rule 30, pattern (right_edge, 1, 0) = (0,1,0) = 2 → output 1
    # Pattern (1,0,0) = 4 → output 1
    # All other cells see (0,0,0) = 0 → output 0
    seed = [1, 0, 0, 0, 0]
    result = evolve(seed, Rule(30), steps=1)[0]
    # pos 0: neighbours (seed[-1]=0, 1, 0) = 010 = 2 → 1
    # pos 1: neighbours (1, 0, 0) = 100 = 4 → 1
    # pos 4: neighbours (0, 0, 1) = 001 = 1 → 1  (right wraps to index 0)
    assert result[0] == 1
    assert result[1] == 1
    assert result[4] == 1
    assert result[2] == 0
    assert result[3] == 0


def test_evolve_does_not_mutate_seed():
    seed = [0, 0, 1, 0, 0]
    original = seed[:]
    evolve(seed, Rule(30), steps=5)
    assert seed == original
