import sys; sys.path.insert(0,"backend")
from domains.admin.service import AdminService
from domains.admin.validation import validate_admin
def test_admin_validation():
    s=AdminService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_admin({"email":"bad"})
    assert len(s.list())==1
