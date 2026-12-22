class WarehousesClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/warehouses",params=q)
    def create(self,**body): return self.http.post("/api/warehouses",json=body)
    def get(self,i): return self.http.get(f"/api/warehouses/{i}")
