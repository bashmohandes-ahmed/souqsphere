import sys; sys.path.insert(0,"backend")
from domains.wishlist.service import WishlistService
from domains.wishlist.validation import validate_wishlist
def test_wishlist_validation():
    s=WishlistService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_wishlist({"email":"bad"})
    assert len(s.list())==1
