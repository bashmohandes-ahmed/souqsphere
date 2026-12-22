import sys; sys.path.insert(0,"backend")
from domains.search.service import SearchService
from domains.search.validation import validate_search
def test_search_validation():
    s=SearchService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_search({"email":"bad"})
    assert len(s.list())==1
