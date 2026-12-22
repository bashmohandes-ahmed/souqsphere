class SellersClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/sellers",params=q)
    def create(self,**body): return self.http.post("/api/sellers",json=body)
    def get(self,i): return self.http.get(f"/api/sellers/{i}")
