class TaxClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/tax",params=q)
    def create(self,**body): return self.http.post("/api/tax",json=body)
    def get(self,i): return self.http.get(f"/api/tax/{i}")
