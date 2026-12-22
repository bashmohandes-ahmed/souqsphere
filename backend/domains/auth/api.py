ROUTES=[("GET","/api/auth"),("POST","/api/auth"),("GET","/api/auth/{id}"),("PATCH","/api/auth/{id}"),("DELETE","/api/auth/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
