def can_make_triangle(a, b, c):
    """
    Checks whether three values can be sides of a triangle.

    A valid triangle must:
    1. Have all sides greater than 0.
    2. Satisfy the triangle inequality rule:
       a + b > c
       a + c > b
       b + c > a
    """

    if a <= 0 or b <= 0 or c <= 0:
        return False

    return a + b > c and a + c > b and b + c > a