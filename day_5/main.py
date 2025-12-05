def get_input(filename: str) -> list[str]:
    with open(filename, 'r', encoding='UTF-8') as f:
        return f.read().split('\n\n')

def check_freshness(check_list: list[str], fresh_list: list[str]):
    fresh_count = 0
    for fresh_range in fresh_list:
        start, stop = fresh_range.split('-')
        item_index = []
        for i, item in enumerate(check_list):
            if int(start) <= int(item) <= int(stop):
                fresh_count += 1
                check_list[i] = '-1'
    return fresh_count

def get_list_ids(ranges: list[str]) -> int:
    intervals = []
    for range_string in ranges:
        try:
            start_str, stop_str = range_string.split('-')
            intervals.append((int(start_str), int(stop_str)))
        except ValueError:
            continue
            
    if not intervals:
        return 0

    intervals.sort()

    merged_intervals = []
    current_start, current_end = intervals[0]

    for next_start, next_end in intervals[1:]:
        if next_start <= current_end + 1:
            current_end = max(current_end, next_end)
        else:
            merged_intervals.append((current_start, current_end))
            current_start, current_end = next_start, next_end

    merged_intervals.append((current_start, current_end))

    total_length = 0
    for start, end in merged_intervals:
        total_length += (end - start + 1)
            
    return total_length

def handle_data(data: list[str]) -> int:
    ranges = data[0].split()
    fresh_check = data[1].split()
    return get_list_ids(ranges)
    return check_freshness(fresh_check, ranges)

if __name__ == '__main__':
    print(get_list_ids(get_input('input.txt')[0].split()))
