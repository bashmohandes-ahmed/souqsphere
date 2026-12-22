import sys; sys.path.insert(0,"backend")
from domains.tax.service import TaxService
from domains.tax.validation import validate_tax
def test_tax_validation():
    s=TaxService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_tax({"email":"bad"})
    assert len(s.list())==1
