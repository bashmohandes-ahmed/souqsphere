class ComplianceClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/compliance",params=q)
    def create(self,**body): return self.http.post("/api/compliance",json=body)
    def get(self,i): return self.http.get(f"/api/compliance/{i}")
