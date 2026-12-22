import sys; sys.path.insert(0,"backend")
from domains.fraud.service import FraudService
from domains.fraud.validation import validate_fraud
def test_fraud_validation():
    s=FraudService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_fraud({"email":"bad"})
    assert len(s.list())==1
