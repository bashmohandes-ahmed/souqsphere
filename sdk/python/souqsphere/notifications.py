class NotificationsClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/notifications",params=q)
    def create(self,**body): return self.http.post("/api/notifications",json=body)
    def get(self,i): return self.http.get(f"/api/notifications/{i}")
