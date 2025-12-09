# AOC2025 - Day 5 - Part 1
# find which ingredients are fresh, if item in range it is fresh

raw_data = """3-5
10-14
16-20
12-18

1
5
8
11
17
32
"""


def main():
    print("Starting Main")
    with open("input.txt", encoding="utf-8") as f:
        read_data = f.read()

    # Parse input
    fresh, ingredients = read_data.split("\n\n")

    ingredients = [int(num) for num in ingredients.split()]

    fresh_ranges = [
        [int(num) for num in line.split("-")] for line in fresh.splitlines()
    ]
    fresh_ranges.sort()
    # print(fresh_ranges)

    total = 0
    for item in ingredients:
        if check_fresh(item, fresh_ranges):
            total += 1
            continue

    print(f"Total fresh ingredients: {total}")


def check_fresh(value, fresh_ranges):
    for r in fresh_ranges:
        if r[0] <= value <= r[1]:
            return True
    return False


if __name__ == "__main__":
    main()
