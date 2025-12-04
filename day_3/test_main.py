from pytest import fixture
from main import find_highest_pair, get_total_voltage


@fixture
def battery_one():
    yield "987654321111111"


@fixture
def battery_two():
    yield "811111111111119"


@fixture
def battery_three():
    yield "234234234234278"


@fixture
def battery_four():
    yield "818181911112111"


@fixture
def battery_rack():
    yield ["987654321111111", 
           "811111111111119", 
           "234234234234278", 
           "818181911112111"]

def test_find_highest_pair_one(battery_one):
    assert find_highest_pair(battery_one) == 987654321111

def test_find_highest_pair_two(battery_two):
    assert find_highest_pair(battery_two) == 811111111119


def test_find_highest_pair_three(battery_three):
    assert find_highest_pair(battery_three) == 434234234278

def test_find_highest_pair_four(battery_four):
    assert find_highest_pair(battery_four) == 888911112111

def test_get_total_voltage(battery_rack):
    assert get_total_voltage(battery_rack) == 3121910778619