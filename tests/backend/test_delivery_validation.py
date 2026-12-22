import sys; sys.path.insert(0,"backend")
from domains.delivery.service import DeliveryService
from domains.delivery.validation import validate_delivery
def test_delivery_validation():
    s=DeliveryService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_delivery({"email":"bad"})
    assert len(s.list())==1
