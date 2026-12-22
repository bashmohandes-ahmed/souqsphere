ROUTES=[("GET","/api/warehouses"),("POST","/api/warehouses"),("GET","/api/warehouses/{id}"),("PATCH","/api/warehouses/{id}"),("DELETE","/api/warehouses/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
