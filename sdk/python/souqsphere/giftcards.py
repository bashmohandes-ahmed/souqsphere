class GiftcardsClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/giftcards",params=q)
    def create(self,**body): return self.http.post("/api/giftcards",json=body)
    def get(self,i): return self.http.get(f"/api/giftcards/{i}")
