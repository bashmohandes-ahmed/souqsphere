class CheckoutClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/checkout",params=q)
    def create(self,**body): return self.http.post("/api/checkout",json=body)
    def get(self,i): return self.http.get(f"/api/checkout/{i}")
