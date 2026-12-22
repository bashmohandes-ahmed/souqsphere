import sys; sys.path.insert(0,"backend")
from domains.payments.service import PaymentsService
from domains.payments.validation import validate_payments
def test_payments_validation():
    s=PaymentsService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_payments({"email":"bad"})
    assert len(s.list())==1
