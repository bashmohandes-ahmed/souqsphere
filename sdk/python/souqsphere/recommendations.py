class RecommendationsClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/recommendations",params=q)
    def create(self,**body): return self.http.post("/api/recommendations",json=body)
    def get(self,i): return self.http.get(f"/api/recommendations/{i}")
