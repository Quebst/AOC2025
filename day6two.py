# AOC2025 - Day 6 - Part 2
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
    lines = [list(line) for line in read_data.splitlines()]
    trans = [list(col) for col in zip(*lines)]
    trans.append([" "])
    total = 0
    count = 0

    for i, line in enumerate(trans):
        if line[-1] != " ":
            # total += count
            symbol = line.pop()
            if symbol == "+":
                count = 0
            else:
                count = 1

        numb = "".join(line).strip()
        if not numb.isnumeric():
            total += count
            print(f"Total: {total} Count: {count}")
            continue

        numb = int(numb)

        if symbol == "+":
            count += numb
        else:
            count = count * numb

    print(f"The total is {total}")


if __name__ == "__main__":
    main()
