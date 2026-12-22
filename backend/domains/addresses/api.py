ROUTES=[("GET","/api/addresses"),("POST","/api/addresses"),("GET","/api/addresses/{id}"),("PATCH","/api/addresses/{id}"),("DELETE","/api/addresses/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
