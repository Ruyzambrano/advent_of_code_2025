from main import transform_ids, find_invalid_sum, check_range, has_double
from pytest import fixture

@fixture
def fake_data():
    yield [
        "11-22",
        "95-115",
        "998-1012",
        "1188511880-1188511890",
        "222220-222224",
        "1698522-1698528",
        "446443-446449",
        "38593856-38593862",
        "565653-565659",
        "824824821-824824827",
        "2121212118-2121212124",
    ]


def test_transform_ids(fake_data):
    assert transform_ids(fake_data) == [
        ["11", "22"],
        ["95", "115"],
        ["998","1012"],
        ["1188511880","1188511890"],
        ["222220","222224"],
        ["1698522","1698528"],
        ["446443","446449"],
        ["38593856","38593862"],
        ["565653","565659"],
        ["824824821","824824827"],
        ["2121212118","2121212124"],
    ]

def test_check_range():
    assert check_range(['11', '22']) == [11, 22]

def test_check_range():
    assert check_range(["95", "115"]) == [99, 111]

def test_find_invalid_sum(fake_data):
    fake_data = transform_ids(fake_data)
    assert find_invalid_sum(fake_data) == 4174379265