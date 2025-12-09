# AOC2025 - Day 4 - Part 2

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
    removed = 0

    while True:
        rolls_removed = remove_rolls(grid)
        if rolls_removed == 0:
            break
        removed += rolls_removed

    print(f"Total rolls: {removed}")


def remove_rolls(grid):
    rolls = 0
    x, y = 1, 1
    max_x = len(grid) - 1
    max_y = len(grid[0]) - 1
    to_remove = []

    # find all rolls to remove, to_remove lists their coordinates
    while x < max_x:
        y = 1
        while y < max_y:
            if grid[x][y] == "@":
                if check_roll(grid, x, y):
                    rolls += 1
                    to_remove.append((x, y))
            y += 1
        x += 1

    # remove the rolls
    for rx, ry in to_remove:
        grid[rx][ry] = "."

    return rolls


def check_roll(grid, x, y):
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    count = 0
    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if grid[nx][ny] == "@":
            count += 1
            if count > 3:
                return False

    return True


if __name__ == "__main__":
    main()
