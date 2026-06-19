class Rule:
    def __init__(self, number: int):
        if not 0 <= number <= 255:
            raise ValueError(f"Rule number must be 0–255, got {number}")
        self._table = {i: (number >> i) & 1 for i in range(8)}

    def __call__(self, left: int, center: int, right: int) -> int:
        return self._table[(left << 2) | (center << 1) | right]


def evolve(cells: list, rule: Rule, steps: int) -> list:
    current = list(cells)
    generations = []
    n = len(current)
    for _ in range(steps):
        current = [rule(current[(i - 1) % n], current[i], current[(i + 1) % n]) for i in range(n)]
        generations.append(current)
    return generations
