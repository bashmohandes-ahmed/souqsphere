import sys; sys.path.insert(0,"backend")
from domains.checkout.service import CheckoutService
from domains.checkout.validation import validate_checkout
def test_checkout_validation():
    s=CheckoutService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_checkout({"email":"bad"})
    assert len(s.list())==1
