ROUTES=[("GET","/api/inventory"),("POST","/api/inventory"),("GET","/api/inventory/{id}"),("PATCH","/api/inventory/{id}"),("DELETE","/api/inventory/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
