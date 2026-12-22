class InvoicesClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/invoices",params=q)
    def create(self,**body): return self.http.post("/api/invoices",json=body)
    def get(self,i): return self.http.get(f"/api/invoices/{i}")
