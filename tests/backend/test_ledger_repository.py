import sys; sys.path.insert(0,"backend")
from domains.ledger.service import LedgerService
from domains.ledger.validation import validate_ledger
def test_ledger_repository():
    s=LedgerService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_ledger({"email":"bad"})
    assert len(s.list())==1
