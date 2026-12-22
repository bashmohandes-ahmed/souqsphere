ROUTES=[("GET","/api/orders"),("POST","/api/orders"),("GET","/api/orders/{id}"),("PATCH","/api/orders/{id}"),("DELETE","/api/orders/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
