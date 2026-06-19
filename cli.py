import argparse
from ca import Rule, evolve

def seed(width: int) -> list:
    row = [0] * width
    row[width // 2] = 1
    return row

def render(generations: list, on: str, off: str) -> None:
    for gen in generations:
        print("".join(on if c else off for c in gen))

def main():
    parser = argparse.ArgumentParser(description="Elementary cellular automaton (Wolfram 256 rules)")
    parser.add_argument("--rule", type=int, default=30, metavar="N", help="Rule number 0–255 (default: 30)")
    parser.add_argument("--width", type=int, default=79, help="Grid width in cells (default: 79)")
    parser.add_argument("--generations", type=int, default=40, help="Number of generations (default: 40)")
    parser.add_argument("--on", default="█", help="Character for live cell (default: █)")
    parser.add_argument("--off", default=" ", help="Character for dead cell (default: space)")
    args = parser.parse_args()

    rule = Rule(args.rule)
    generations = evolve(seed(args.width), rule, args.generations)
    render(generations, args.on, args.off)

if __name__ == "__main__":
    main()
