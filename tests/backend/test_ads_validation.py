import sys; sys.path.insert(0,"backend")
from domains.ads.service import AdsService
from domains.ads.validation import validate_ads
def test_ads_validation():
    s=AdsService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_ads({"email":"bad"})
    assert len(s.list())==1
