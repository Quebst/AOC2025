# AOC2025 - Day 2 - Part 1

raw_data = """11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"""


def main():
    print("Starting Main")
    with open("input.txt", encoding="utf-8") as f:
        read_data = f.read()

    # process id ranges,
    data = [pair.split("-") for pair in read_data.split(",") if pair]
    total = 0
    # print(data)

    for pair in data:
        start = int(pair[0])
        end = int(pair[1])

        for id in range(start, end + 1):
            if check_id(id):
                total += id
                print(f"Valid ID Found: {id}")

    print(f"Total Sum of Valid IDs: {total}")


def check_id(id):
    # print(f"Checking ID: {id}")
    str_id = str(id)
    mid = len(str_id) // 2

    first = str_id[:mid]
    second = str_id[mid:]

    if first == second:
        return True

    return False


if __name__ == "__main__":
    main()
