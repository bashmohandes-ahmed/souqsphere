class PaymentsClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/payments",params=q)
    def create(self,**body): return self.http.post("/api/payments",json=body)
    def get(self,i): return self.http.get(f"/api/payments/{i}")
