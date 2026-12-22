import sys; sys.path.insert(0,"backend")
from domains.media.service import MediaService
from domains.media.validation import validate_media
def test_media_validation():
    s=MediaService(); r=s.create(name="x",amount=10)
    assert s.get(r.id).payload["name"]=="x"
    assert validate_media({"email":"bad"})
    assert len(s.list())==1
