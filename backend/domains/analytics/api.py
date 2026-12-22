ROUTES=[("GET","/api/analytics"),("POST","/api/analytics"),("GET","/api/analytics/{id}"),("PATCH","/api/analytics/{id}"),("DELETE","/api/analytics/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
