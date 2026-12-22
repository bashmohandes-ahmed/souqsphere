import sys; sys.path.insert(0,"backend")
from domains.returns.service import ReturnsService
from domains.returns.validation import validate_returns
def test_returns_validation():
    s=ReturnsService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_returns({"email":"bad"})
    assert len(s.list())==1
