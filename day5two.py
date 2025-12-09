# AOC2025 - Day 5 - Part 2
# find which ingredients are fresh, overlapping ranges count as one
# 359913027576322


# sample modified, added 9-10, total should be 15
raw_data = """3-5
10-14
16-20
12-18
9-10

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
    fresh, temp = read_data.split("\n\n")
    total = 0

    fresh_ranges = [
        [int(num) for num in line.split("-")] for line in fresh.splitlines()
    ]
    fresh_ranges.sort()
    # print(fresh_ranges)

    ranges = merge_ranges(fresh_ranges)

    # zeros out redundent ranges, need to skip or get phantom +1's
    for pair in ranges:
        if pair[0] != 0:
            total += pair[1] - pair[0] + 1

    print(f"Total fresh ingredients: {total}")


def merge_ranges(ranges):
    for i in range(len(ranges)):
        next = i + 1
        if next >= len(ranges):
            break
        if ranges[i][1] >= ranges[next][0]:
            bottom = ranges[i][0]
            top = max(ranges[i][1], ranges[next][1])
            ranges[next] = [bottom, top]
            ranges[i] = [0, 0]

    return ranges


if __name__ == "__main__":
    main()
