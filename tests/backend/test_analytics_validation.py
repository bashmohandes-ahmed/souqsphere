import sys; sys.path.insert(0,"backend")
from domains.analytics.service import AnalyticsService
from domains.analytics.validation import validate_analytics
def test_analytics_validation():
    s=AnalyticsService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_analytics({"email":"bad"})
    assert len(s.list())==1
