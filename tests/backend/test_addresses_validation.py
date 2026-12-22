import sys; sys.path.insert(0,"backend")
from domains.addresses.service import AddressesService
from domains.addresses.validation import validate_addresses
def test_addresses_validation():
    s=AddressesService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_addresses({"email":"bad"})
    assert len(s.list())==1
