from main import  check_freshness, get_list_ids

from pytest import fixture

@fixture
def test_fresh_list():
    yield ['3-5', '10-14', '16-20', '12-18']

@fixture
def test_ranges():
    yield  ['1','5','8','11','17','32']


def test_check_freshness(test_ranges, test_fresh_list):
    assert check_freshness(test_ranges, test_fresh_list) == 3

def test_get_list_ids(test_fresh_list):
    assert get_list_ids(test_fresh_list) == 14