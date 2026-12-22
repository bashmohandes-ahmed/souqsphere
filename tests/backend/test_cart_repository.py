import sys; sys.path.insert(0,"backend")
from domains.cart.service import CartService
from domains.cart.validation import validate_cart
def test_cart_repository():
    s=CartService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_cart({"email":"bad"})
    assert len(s.list())==1
