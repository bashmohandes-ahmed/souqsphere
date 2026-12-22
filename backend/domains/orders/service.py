from .models import OrdersRecord
from .repository import OrdersRepository
class OrdersService:
    def __init__(self,repo=None): self.repo=repo or OrdersRepository()
    def create(self,**payload):
        if payload.get("amount",0)<0: raise ValueError("amount must be >= 0")
        return self.repo.save(OrdersRecord(payload=payload))
    def get(self,i):
        r=self.repo.get(i)
        if not r: raise KeyError(f"orders {i} not found")
        return r
    def list(self,limit=50): return self.repo.list(limit)
