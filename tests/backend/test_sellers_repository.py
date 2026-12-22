import sys; sys.path.insert(0,"backend")
from domains.sellers.service import SellersService
from domains.sellers.validation import validate_sellers
def test_sellers_repository():
    s=SellersService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_sellers({"email":"bad"})
    assert len(s.list())==1
