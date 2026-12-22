ROUTES=[("GET","/api/catalog"),("POST","/api/catalog"),("GET","/api/catalog/{id}"),("PATCH","/api/catalog/{id}"),("DELETE","/api/catalog/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
