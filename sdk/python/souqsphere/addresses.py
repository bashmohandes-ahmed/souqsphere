class AddressesClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/addresses",params=q)
    def create(self,**body): return self.http.post("/api/addresses",json=body)
    def get(self,i): return self.http.get(f"/api/addresses/{i}")
