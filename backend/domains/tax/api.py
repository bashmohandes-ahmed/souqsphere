ROUTES=[("GET","/api/tax"),("POST","/api/tax"),("GET","/api/tax/{id}"),("PATCH","/api/tax/{id}"),("DELETE","/api/tax/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
