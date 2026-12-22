ROUTES=[("GET","/api/recommendations"),("POST","/api/recommendations"),("GET","/api/recommendations/{id}"),("PATCH","/api/recommendations/{id}"),("DELETE","/api/recommendations/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
