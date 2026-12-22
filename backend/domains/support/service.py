from .models import SupportRecord
from .repository import SupportRepository
class SupportService:
    def __init__(self,repo=None): self.repo=repo or SupportRepository()
    def create(self,**payload):
        if payload.get("amount",0)<0: raise ValueError("amount must be >= 0")
        return self.repo.save(SupportRecord(payload=payload))
    def get(self,i):
        r=self.repo.get(i)
        if not r: raise KeyError(f"support {i} not found")
        return r
    def list(self,limit=50): return self.repo.list(limit)
