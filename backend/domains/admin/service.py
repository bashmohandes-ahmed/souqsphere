from .models import AdminRecord
from .repository import AdminRepository
class AdminService:
    def __init__(self,repo=None): self.repo=repo or AdminRepository()
    def create(self,**payload):
        if payload.get("amount",0)<0: raise ValueError("amount must be >= 0")
        return self.repo.save(AdminRecord(payload=payload))
    def get(self,i):
        r=self.repo.get(i)
        if not r: raise KeyError(f"admin {i} not found")
        return r
    def list(self,limit=50): return self.repo.list(limit)
