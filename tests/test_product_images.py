import json,pathlib
root=pathlib.Path(__file__).parent.parent
d=json.loads((root/'data/real-products.json').read_text())
assert len(d)==240 and all(p.get('image','').startswith('https://') for p in d)
assert len({p['image'] for p in d})>=220
h=(root/'index.html').read_text(); assert 'imgTag(p)' in h and 'minmax(200px' in h
print('product images ok',len(d))
