ROUTES=[("GET","/api/search"),("POST","/api/search"),("GET","/api/search/{id}"),("PATCH","/api/search/{id}"),("DELETE","/api/search/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
