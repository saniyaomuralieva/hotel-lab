from triangle import can_make_triangle


def test_valid_triangle_3_4_5():
    assert can_make_triangle(3, 4, 5) == True


def test_valid_equilateral_triangle():
    assert can_make_triangle(5, 5, 5) == True


def test_invalid_when_sum_equals_third_side():
    assert can_make_triangle(1, 2, 3) == False


def test_invalid_when_one_side_is_too_long():
    assert can_make_triangle(1, 2, 10) == False


def test_invalid_with_zero_side():
    assert can_make_triangle(0, 4, 5) == False


def test_invalid_with_negative_side():
    assert can_make_triangle(-1, 4, 5) == False


def test_valid_decimal_triangle():
    assert can_make_triangle(2.5, 3.5, 4.5) == True