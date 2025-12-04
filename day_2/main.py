def get_input(file: str) -> str:
    with open(file, "r", encoding="UTF-8") as f:
        return f.read().split(",")


def transform_ids(id_list: str) -> list[list[str]]:
    return [ ids.split("-") for ids in id_list]

def check_range(id_range: list[list[str]]) -> int:
    start = int(id_range[0])
    end = int(id_range[1]) +1
    invalid = []
    for i in range(start, end):
        if has_double(str(i)):
            invalid.append(i)
    return invalid

def has_double(number: str) -> bool:
    for i in range(1, len(number)):
        if len(number) % i == 0:
            substring = number[:i]
            if substring*(len(number)//i) == number:
                return True
    return False
        
def find_invalid_sum(list_ids) -> list[int]:
    sums = []
    for id_range in list_ids:
        sums.extend(check_range(id_range))
    return sum(sums)

if __name__ == '__main__':
    print(find_invalid_sum( transform_ids(get_input('input.txt'))))