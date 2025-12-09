# AOC2025 - Day 7 - Part 1
import math

raw_data = """.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
...............
"""


def main():
    print("Starting Main")
    with open("input.txt", encoding="utf-8") as f:
        read_data = f.read()

    # Parse input
    lines = read_data.splitlines()
    grid = [list(line) for line in lines]

    temp = grid.pop(0)
    s_location = temp.index("S")
    grid[0][s_location] = "|"

    lazers = {s_location}
    next_lazer = set()
    splits = 0

    for line in grid:
        for i, char in enumerate(line):
            if i in lazers:
                if char == "^":
                    next_lazer.add(i - 1)
                    next_lazer.add(i + 1)
                    splits += 1
                elif char == "." or char == "|":
                    line[i] = "|"
                    next_lazer.add(i)

        lazers = next_lazer
        next_lazer = set()

    print(f"Number of splits: {splits}")


if __name__ == "__main__":
    main()
