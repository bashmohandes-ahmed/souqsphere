ROUTES=[("GET","/api/fraud"),("POST","/api/fraud"),("GET","/api/fraud/{id}"),("PATCH","/api/fraud/{id}"),("DELETE","/api/fraud/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
