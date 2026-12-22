import sys; sys.path.insert(0,"backend")
from domains.auth.service import AuthService
from domains.auth.validation import validate_auth
def test_auth_validation():
    s=AuthService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_auth({"email":"bad"})
    assert len(s.list())==1
