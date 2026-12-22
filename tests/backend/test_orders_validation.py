import sys; sys.path.insert(0,"backend")
from domains.orders.service import OrdersService
from domains.orders.validation import validate_orders
def test_orders_validation():
    s=OrdersService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_orders({"email":"bad"})
    assert len(s.list())==1
