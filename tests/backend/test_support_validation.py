import sys; sys.path.insert(0,"backend")
from domains.support.service import SupportService
from domains.support.validation import validate_support
def test_support_validation():
    s=SupportService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_support({"email":"bad"})
    assert len(s.list())==1
