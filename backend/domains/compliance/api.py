ROUTES=[("GET","/api/compliance"),("POST","/api/compliance"),("GET","/api/compliance/{id}"),("PATCH","/api/compliance/{id}"),("DELETE","/api/compliance/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
