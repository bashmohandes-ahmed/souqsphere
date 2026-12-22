class RecommendationsRepository:
    """In-memory adapter; Postgres adapter shares this interface (see db/)."""
    def __init__(self): self._rows={}
    def save(self,r): self._rows[r.id]=r; return r
    def get(self,i): return self._rows.get(i)
    def list(self,limit=50): return list(self._rows.values())[:limit]
    def delete(self,i): return self._rows.pop(i,None) is not None
