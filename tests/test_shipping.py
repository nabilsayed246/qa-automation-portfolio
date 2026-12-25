from shipping import calculate_shipping
import pytest

@pytest.fixture
def non_member():
    return False

def test_nonmember_fee (non_member):
    actual = calculate_shipping(50,non_member)
    assert actual ==10

def test_member_fee():
    actual =calculate_shipping(50,True)
    assert actual==0 

@pytest.mark.parametrize("order_total,expected",[
    (99.99,10),
    (100.00,0),
    (100.01,0)
])

def test_order_limits(order_total, expected,non_member):
    actual=calculate_shipping(order_total,non_member)
    assert actual==expected

def test_negative_order():
    with pytest.raises(ValueError):
        calculate_shipping(-10,False)
