
def calculate_total(price, quantity):
    return price * quantity


def test_calculate_total():
    assert calculate_total(100, 2) == 200


def test_calculate_total_with_zero_quantity():
    assert calculate_total(100, 0) == 0