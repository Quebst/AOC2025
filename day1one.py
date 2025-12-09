# AOC2025 - Day 1 - Part One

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
        dial = move_dial(dial, line)
        # print(f"Dial moved to: {dial}")
        if dial == 0:
            count += 1

    print(f"Count: {count}")


def move_dial(dial, combo):
    direct = combo[0]
    steps = int(combo[1:])
    # print(f"Current direct: {direct}, steps: {steps}")

    if direct == "L":
        dial -= steps
    elif direct == "R":
        dial += steps

    while dial < 0:
        dial += 100

    while dial > 99:
        dial -= 100

    return dial


if __name__ == "__main__":
    main()
