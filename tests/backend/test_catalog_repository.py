import sys; sys.path.insert(0,"backend")
from domains.catalog.service import CatalogService
from domains.catalog.validation import validate_catalog
def test_catalog_repository():
    s=CatalogService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_catalog({"email":"bad"})
    assert len(s.list())==1
