def get_input(filename: str) -> list[str]:
    with open(filename, 'r', encoding='UTF-8') as f:
        return [list(line) for line in f.read().splitlines()]
    
def add_padding(array_matrix: list[list[str]]) -> list[list[str]]:

    padding_row = ["."]*(len(array_matrix[0]) + 2)
    for row in array_matrix:
        row.insert(0, ".")
        row.append(".")
    array_matrix.insert(0, padding_row)
    array_matrix.append(padding_row)
    return array_matrix


def check_neighbours(array_matrix: list[list[str]], row: int, column: int) -> bool:
    arroba_count = 0
    for i in [-1, 0, 1]:
        for j in [-1, 0, 1]:
            if array_matrix[row+i][column+j] == '@':
                arroba_count += 1
            if arroba_count > 4:
                return False
            
    return True

def check_matrix(array_matrix: list[list[str]], total_count: int = 0) -> int:
    count_rolls = 0
    for i, row in enumerate(array_matrix):
        for j, column in enumerate(row):
            if column == '@':
                if check_neighbours(array_matrix, i, j):
                    count_rolls += 1
                    total_count += 1
                    array_matrix[i][j] = '.'
    if count_rolls > 0:
        return check_matrix(array_matrix, total_count)
    return total_count

if __name__ == '__main__':
    print(check_matrix(add_padding(get_input('input.txt'))))