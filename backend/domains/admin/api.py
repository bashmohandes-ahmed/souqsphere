ROUTES=[("GET","/api/admin"),("POST","/api/admin"),("GET","/api/admin/{id}"),("PATCH","/api/admin/{id}"),("DELETE","/api/admin/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
