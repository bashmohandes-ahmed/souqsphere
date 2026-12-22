ROUTES=[("GET","/api/loyalty"),("POST","/api/loyalty"),("GET","/api/loyalty/{id}"),("PATCH","/api/loyalty/{id}"),("DELETE","/api/loyalty/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
