import sys; sys.path.insert(0,"backend")
from domains.shipping.service import ShippingService
from domains.shipping.validation import validate_shipping
def test_shipping_repository():
    s=ShippingService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_shipping({"email":"bad"})
    assert len(s.list())==1
