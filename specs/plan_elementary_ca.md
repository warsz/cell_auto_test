# Specification: Elementary Cellular Automaton

## What it is

An elementary cellular automaton (ECA) is a 1-dimensional, binary, nearest-neighbour automaton.
It evolves a row of cells — each either 0 (dead) or 1 (alive) — one generation at a time.
Stephen Wolfram catalogued all 256 possible rules in "A New Kind of Science" (2002).

## Rule encoding

Each cell's next state depends on its current value and its two immediate neighbours:
three binary inputs → one binary output.

There are 2³ = 8 possible 3-cell patterns, numbered by their binary value:

| Pattern index | Left | Centre | Right | Binary |
|---------------|------|--------|-------|--------|
| 7             | 1    | 1      | 1     | 111    |
| 6             | 1    | 1      | 0     | 110    |
| 5             | 1    | 0      | 1     | 101    |
| 4             | 1    | 0      | 0     | 100    |
| 3             | 0    | 1      | 1     | 011    |
| 2             | 0    | 1      | 0     | 010    |
| 1             | 0    | 0      | 1     | 001    |
| 0             | 0    | 0      | 0     | 000    |

A **rule number** (0–255) encodes the 8 outputs as its bits.
Bit `i` of the rule number is the output for pattern `i`.

### Example: Rule 30 (binary 00011110)

| Pattern | 111 | 110 | 101 | 100 | 011 | 010 | 001 | 000 |
|---------|-----|-----|-----|-----|-----|-----|-----|-----|
| Output  |  0  |  0  |  0  |  1  |  1  |  1  |  1  |  0  |

Ground truth for Rule 30, generation 1 from a single centre cell:

```
Seed:  0 0 0 1 0 0 0
Gen1:  0 0 1 1 1 0 0
```

Derivation for each position in the width-7 case (0-indexed, wrapping):
- pos 2: neighbours (0,0,1) = pattern 1 → output 1
- pos 3: neighbours (0,1,0) = pattern 2 → output 1
- pos 4: neighbours (1,0,0) = pattern 4 → output 1
- pos 5: neighbours (0,0,0) = pattern 0 → output 0

## Boundary condition

The grid **wraps**. Cell 0's left neighbour is cell N-1, and cell N-1's right neighbour is cell 0.

## Initial state

Unless otherwise specified, the seed is a row of zeros with a single 1 at the centre index
(`width // 2`).

## Evolution

Applying the rule for `steps` iterations produces `steps` new generations.
The seed itself is generation 0 and is not included in the returned list.

## Constraints

- Rule number must be an integer in [0, 255]. Values outside this range are invalid.
- Width must be a positive integer.
- Steps must be a non-negative integer (0 steps returns an empty list).
