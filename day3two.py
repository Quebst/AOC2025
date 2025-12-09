# AOC2025 - Day 3 - Part 2
# 169019504359949

raw_data = """987654321111111
811111111111119
234234234234278
818181911112111"""


def main():
    print("Starting Main")
    with open("input.txt", encoding="utf-8") as f:
        read_data = f.read()

    batteries = read_data.splitlines()
    total = 0
    for battery in batteries:
        total += int(max_voltage(battery))

    print(f"Total voltage is {total}")


# find leftmost high number, cannot be last digit
# second digit is highest to the right of the left
def max_voltage(battery):

    index = 0
    l_book = 0
    r_book = len(battery)
    combo = ""
    ACTIVE_BATTERIES = 12

    while len(combo) < ACTIVE_BATTERIES:
        left = l_book
        right = r_book - (ACTIVE_BATTERIES - len(combo)) + 1
        possibles = battery[left:right]
        char = max(possibles)
        index = possibles.index(char) + l_book
        combo += battery[index]
        l_book = index + 1

    power = int(combo)
    # print(f"Battery {battery} max voltage is {power}")
    return power


if __name__ == "__main__":
    main()
