import sys; sys.path.insert(0,"backend")
from domains.pricing.service import PricingService
from domains.pricing.validation import validate_pricing
def test_pricing_validation():
    s=PricingService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_pricing({"email":"bad"})
    assert len(s.list())==1
