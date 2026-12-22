ROUTES=[("GET","/api/cart"),("POST","/api/cart"),("GET","/api/cart/{id}"),("PATCH","/api/cart/{id}"),("DELETE","/api/cart/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
