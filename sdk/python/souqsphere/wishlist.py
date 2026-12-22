class WishlistClient:
    def __init__(self,http): self.http=http
    def list(self,**q): return self.http.get("/api/wishlist",params=q)
    def create(self,**body): return self.http.post("/api/wishlist",json=body)
    def get(self,i): return self.http.get(f"/api/wishlist/{i}")
