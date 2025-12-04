def get_input(file: str) -> list[str]:
    with open(file, "r", encoding="UTF-8") as f:
        return f.read().splitlines()


def transform_data(instructions: list[str]) -> list[int]:
    return [
        int(instruction.replace("R", "").replace("L", "-"))
        for instruction in instructions
    ]


def count_zeroes(clicks: list[int]) -> int:
    zero_counts = 0
    dial = 50
    for click in clicks:
        for _ in range(abs(click)):
            if click < 0:
                dial -= 1
            else:
                dial += 1
            if dial > 99:
                dial = 0
            if dial < 0:
                dial = 99
            if dial == 0:
                zero_counts += 1
    return zero_counts


if __name__ == "__main__":
    print(count_zeroes(transform_data(get_input("input.txt"))))
