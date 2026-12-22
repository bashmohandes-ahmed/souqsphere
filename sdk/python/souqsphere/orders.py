class OrdersClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/orders",params=q)
    def create(self,**body): return self.http.post("/api/orders",json=body)
    def get(self,i): return self.http.get(f"/api/orders/{i}")
