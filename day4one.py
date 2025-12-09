# AOC2025 - Day 4 - Part 1
# 169019504359949

raw_data = """..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.
"""


def main():
    print("Starting Main")
    with open("input.txt", encoding="utf-8") as f:
        read_data = f.read()

    # Create a bordered 2d grid
    lines = read_data.splitlines()
    middle = [["."] + list(line) + ["."] for line in lines]
    grid = [["."] * (len(middle[0]))] + middle + [["."] * (len(middle[0]))]

    rolls = 0
    x, y = 1, 1
    max_x = len(grid) - 1
    max_y = len(grid[0]) - 1

    while x < max_x:
        y = 1
        while y < max_y:
            if grid[x][y] == "@":
                if check_roll(grid, x, y):
                    rolls += 1
            y += 1

        x += 1

    print(f"Total rolls: {rolls}")


def check_roll(grid, x, y):
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    count = 0
    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if grid[nx][ny] == "@":
            count += 1
            if count > 3:
                return False

    # print(f"Roll at ({x},{y}) is valid with {count} adjacent '@'")
    return True


if __name__ == "__main__":
    main()
