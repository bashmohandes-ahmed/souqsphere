import sys; sys.path.insert(0,"backend")
from domains.notifications.service import NotificationsService
from domains.notifications.validation import validate_notifications
def test_notifications_repository():
    s=NotificationsService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_notifications({"email":"bad"})
    assert len(s.list())==1
