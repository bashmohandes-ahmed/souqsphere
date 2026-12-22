ROUTES=[("GET","/api/shipping"),("POST","/api/shipping"),("GET","/api/shipping/{id}"),("PATCH","/api/shipping/{id}"),("DELETE","/api/shipping/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
