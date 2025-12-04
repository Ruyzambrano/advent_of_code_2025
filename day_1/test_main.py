from main import count_zeroes


def test_count_zeroes():
    clicks = ["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]
    transformed_clicks = [-68, -30, 48, -5, 60, -55, -1, -99, 14, -82]
    assert count_zeroes(transformed_clicks) == 6