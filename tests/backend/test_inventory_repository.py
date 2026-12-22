import sys; sys.path.insert(0,"backend")
from domains.inventory.service import InventoryService
from domains.inventory.validation import validate_inventory
def test_inventory_repository():
    s=InventoryService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_inventory({"email":"bad"})
    assert len(s.list())==1
