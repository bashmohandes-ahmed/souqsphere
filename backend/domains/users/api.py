ROUTES=[("GET","/api/users"),("POST","/api/users"),("GET","/api/users/{id}"),("PATCH","/api/users/{id}"),("DELETE","/api/users/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
