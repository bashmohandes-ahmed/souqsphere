import sys; sys.path.insert(0,"backend")
from domains.invoices.service import InvoicesService
from domains.invoices.validation import validate_invoices
def test_invoices_validation():
    s=InvoicesService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_invoices({"email":"bad"})
    assert len(s.list())==1
