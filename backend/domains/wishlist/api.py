ROUTES=[("GET","/api/wishlist"),("POST","/api/wishlist"),("GET","/api/wishlist/{id}"),("PATCH","/api/wishlist/{id}"),("DELETE","/api/wishlist/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
