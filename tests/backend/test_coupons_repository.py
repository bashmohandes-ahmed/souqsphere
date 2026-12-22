import sys; sys.path.insert(0,"backend")
from domains.coupons.service import CouponsService
from domains.coupons.validation import validate_coupons
def test_coupons_repository():
    s=CouponsService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_coupons({"email":"bad"})
    assert len(s.list())==1
