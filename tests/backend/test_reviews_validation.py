import sys; sys.path.insert(0,"backend")
from domains.reviews.service import ReviewsService
from domains.reviews.validation import validate_reviews
def test_reviews_validation():
    s=ReviewsService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_reviews({"email":"bad"})
    assert len(s.list())==1
