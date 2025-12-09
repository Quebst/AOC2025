# AOC2025 - Day 6 - Part 1
import math

raw_data = """123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  
"""


def main():
    print("Starting Main")
    with open("input.txt", encoding="utf-8") as f:
        read_data = f.read()

    # Parse input
    # lines = raw_data.splitlines()
    lines = [line.split() for line in raw_data.strip().splitlines()]
    cols = [[int(x) if x.isdigit() else x for x in col] for col in zip(*lines)]
    total = 0

    for col in cols:
        opp = col.pop()
        if opp == "+":
            total += sum(col)
        else:
            total += math.prod(col)

    print(f"The total is {total}")


if __name__ == "__main__":
    main()
