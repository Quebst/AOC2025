# AOC2025 - Day 1 - Part Two
# 6835 is too low, too low 7441

raw_data = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82
"""


def main():
    print("Starting Main")
    with open("input.txt", encoding="utf-8") as f:
        read_data = f.read()
    lines = read_data.splitlines()

    dial = 50
    count = 0

    for line in lines:
        dial, zeros = move_dial(dial, line)
        # print(f"Dial moved to: {dial}")
        # if dial == 0:
        #    count += 1
        count += zeros

    print(f"Count: {count} Final Dial Position: {dial}")


def move_dial(dial, combo):
    direct = combo[0]
    steps = int(combo[1:])

    turns, leftover = divmod(steps, 100)

    if direct == "L":
        dial, zeros = move_left(dial, leftover)
    elif direct == "R":
        dial, zeros = move_right(dial, leftover)

    # print(f"Moved {combo}, dial now at {dial}, zeros crossed: {count}")

    return dial, turns + zeros


def move_right(dial, leftovers):
    zeros = 0

    if (dial + leftovers) > 99:
        zeros += 1
    dial = (dial + leftovers) % 100

    return dial, zeros


def move_left(dial, leftovers):

    new_dial = dial - leftovers
    if (new_dial) == 0:
        return 0, 1

    elif (new_dial) < 0:
        new_dial += 100
        if dial == 0:
            return new_dial, 0
        return new_dial, 1

    elif (new_dial) > 0:
        return new_dial, 0


if __name__ == "__main__":
    main()
