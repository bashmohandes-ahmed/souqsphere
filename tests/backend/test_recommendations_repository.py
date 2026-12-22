import sys; sys.path.insert(0,"backend")
from domains.recommendations.service import RecommendationsService
from domains.recommendations.validation import validate_recommendations
def test_recommendations_repository():
    s=RecommendationsService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_recommendations({"email":"bad"})
    assert len(s.list())==1
