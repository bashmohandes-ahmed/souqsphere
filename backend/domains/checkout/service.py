from .models import CheckoutRecord
from .repository import CheckoutRepository
class CheckoutService:
    def __init__(self,repo=None): self.repo=repo or CheckoutRepository()
    def create(self,**payload):
        if payload.get("amount",0)<0: raise ValueError("amount must be >= 0")
        return self.repo.save(CheckoutRecord(payload=payload))
    def get(self,i):
        r=self.repo.get(i)
        if not r: raise KeyError(f"checkout {i} not found")
        return r
    def list(self,limit=50): return self.repo.list(limit)
