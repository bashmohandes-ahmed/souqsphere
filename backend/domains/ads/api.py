ROUTES=[("GET","/api/ads"),("POST","/api/ads"),("GET","/api/ads/{id}"),("PATCH","/api/ads/{id}"),("DELETE","/api/ads/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
