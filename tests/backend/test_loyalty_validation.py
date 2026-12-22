import sys; sys.path.insert(0,"backend")
from domains.loyalty.service import LoyaltyService
from domains.loyalty.validation import validate_loyalty
def test_loyalty_validation():
    s=LoyaltyService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_loyalty({"email":"bad"})
    assert len(s.list())==1
