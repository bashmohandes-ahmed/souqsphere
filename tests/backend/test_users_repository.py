import sys; sys.path.insert(0,"backend")
from domains.users.service import UsersService
from domains.users.validation import validate_users
def test_users_repository():
    s=UsersService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_users({"email":"bad"})
    assert len(s.list())==1
