ROUTES=[("GET","/api/disputes"),("POST","/api/disputes"),("GET","/api/disputes/{id}"),("PATCH","/api/disputes/{id}"),("DELETE","/api/disputes/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
