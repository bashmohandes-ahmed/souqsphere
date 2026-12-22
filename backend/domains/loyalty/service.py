from .models import LoyaltyRecord
from .repository import LoyaltyRepository
class LoyaltyService:
    def __init__(self,repo=None): self.repo=repo or LoyaltyRepository()
    def create(self,**payload):
        if payload.get("amount",0)<0: raise ValueError("amount must be >= 0")
        return self.repo.save(LoyaltyRecord(payload=payload))
    def get(self,i):
        r=self.repo.get(i)
        if not r: raise KeyError(f"loyalty {i} not found")
        return r
    def list(self,limit=50): return self.repo.list(limit)
