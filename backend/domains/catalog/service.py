from .models import CatalogRecord
from .repository import CatalogRepository
class CatalogService:
    def __init__(self,repo=None): self.repo=repo or CatalogRepository()
    def create(self,**payload):
        if payload.get("amount",0)<0: raise ValueError("amount must be >= 0")
        return self.repo.save(CatalogRecord(payload=payload))
    def get(self,i):
        r=self.repo.get(i)
        if not r: raise KeyError(f"catalog {i} not found")
        return r
    def list(self,limit=50): return self.repo.list(limit)
