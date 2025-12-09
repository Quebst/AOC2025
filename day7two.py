# AOC2025 - Day 7 - Part 2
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

    lazers = [0] * len(grid[0])
    lazers[s_location] = 1
    next_lazer = [0] * len(grid[0])

    for line in grid:
        for i, char in enumerate(line):
            if lazers[i] > 0:
                if char == "^":
                    next_lazer[i - 1] += lazers[i]
                    next_lazer[i + 1] += lazers[i]
                elif char == "." or char == "|":
                    line[i] = "|"
                    next_lazer[i] += lazers[i]

        lazers = next_lazer
        next_lazer = [0] * len(grid[0])

    print(f"Total Beams: {sum(lazers)}")


if __name__ == "__main__":
    main()
