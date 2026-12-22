class PricingClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/pricing",params=q)
    def create(self,**body): return self.http.post("/api/pricing",json=body)
    def get(self,i): return self.http.get(f"/api/pricing/{i}")
