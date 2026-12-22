import sys; sys.path.insert(0,"backend")
from domains.warehouses.service import WarehousesService
from domains.warehouses.validation import validate_warehouses
def test_warehouses_validation():
    s=WarehousesService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_warehouses({"email":"bad"})
    assert len(s.list())==1
