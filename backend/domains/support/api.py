ROUTES=[("GET","/api/support"),("POST","/api/support"),("GET","/api/support/{id}"),("PATCH","/api/support/{id}"),("DELETE","/api/support/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
