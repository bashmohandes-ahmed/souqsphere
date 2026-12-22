import sys; sys.path.insert(0,"backend")
from domains.giftcards.service import GiftcardsService
from domains.giftcards.validation import validate_giftcards
def test_giftcards_validation():
    s=GiftcardsService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_giftcards({"email":"bad"})
    assert len(s.list())==1
