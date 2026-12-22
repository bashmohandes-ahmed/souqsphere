import sys; sys.path.insert(0,"backend")
from domains.compliance.service import ComplianceService
from domains.compliance.validation import validate_compliance
def test_compliance_validation():
    s=ComplianceService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_compliance({"email":"bad"})
    assert len(s.list())==1
