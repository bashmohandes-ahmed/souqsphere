class MediaClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/media",params=q)
    def create(self,**body): return self.http.post("/api/media",json=body)
    def get(self,i): return self.http.get(f"/api/media/{i}")
