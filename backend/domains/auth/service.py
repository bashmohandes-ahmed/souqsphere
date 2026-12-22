from .models import AuthRecord
from .repository import AuthRepository
class AuthService:
    def __init__(self,repo=None): self.repo=repo or AuthRepository()
    def create(self,**payload):
        if payload.get("amount",0)<0: raise ValueError("amount must be >= 0")
        return self.repo.save(AuthRecord(payload=payload))
    def get(self,i):
        r=self.repo.get(i)
        if not r: raise KeyError(f"auth {i} not found")
        return r
    def list(self,limit=50): return self.repo.list(limit)
