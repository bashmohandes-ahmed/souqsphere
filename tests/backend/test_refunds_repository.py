import sys; sys.path.insert(0,"backend")
from domains.refunds.service import RefundsService
from domains.refunds.validation import validate_refunds
def test_refunds_repository():
    s=RefundsService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_refunds({"email":"bad"})
    assert len(s.list())==1
