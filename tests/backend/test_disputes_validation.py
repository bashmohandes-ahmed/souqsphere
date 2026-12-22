import sys; sys.path.insert(0,"backend")
from domains.disputes.service import DisputesService
from domains.disputes.validation import validate_disputes
def test_disputes_validation():
    s=DisputesService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_disputes({"email":"bad"})
    assert len(s.list())==1
