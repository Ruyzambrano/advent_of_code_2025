def get_input(file_name) -> list[str]:
    with open(file_name, 'r', encoding='UTF-8') as f:
        return f.read().splitlines()


def find_highest_pair(battery_rack: str, total_available_batteries: int= 12) -> int:
    digits_to_remove = len(battery_rack) - total_available_batteries

    result = []
    for digit in battery_rack:
        while result and digits_to_remove > 0 and result[-1] < digit:
            result.pop()
            digits_to_remove -= 1
        result.append(digit)
    return int(''.join(result[:total_available_batteries]))


def get_total_voltage(battery_rack_list: list[str]) -> int:
    return sum([find_highest_pair(battery_rack, 12) for battery_rack in battery_rack_list])


if __name__ == '__main__':
    print(get_total_voltage(get_input('input.txt')))