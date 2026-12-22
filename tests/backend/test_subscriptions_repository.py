import sys; sys.path.insert(0,"backend")
from domains.subscriptions.service import SubscriptionsService
from domains.subscriptions.validation import validate_subscriptions
def test_subscriptions_repository():
    s=SubscriptionsService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_subscriptions({"email":"bad"})
    assert len(s.list())==1
