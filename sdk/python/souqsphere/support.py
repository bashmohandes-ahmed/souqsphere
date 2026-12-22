class SupportClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/support",params=q)
    def create(self,**body): return self.http.post("/api/support",json=body)
    def get(self,i): return self.http.get(f"/api/support/{i}")
