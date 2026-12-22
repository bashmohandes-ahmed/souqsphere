ROUTES=[("GET","/api/sellers"),("POST","/api/sellers"),("GET","/api/sellers/{id}"),("PATCH","/api/sellers/{id}"),("DELETE","/api/sellers/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
