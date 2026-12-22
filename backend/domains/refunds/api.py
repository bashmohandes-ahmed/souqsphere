ROUTES=[("GET","/api/refunds"),("POST","/api/refunds"),("GET","/api/refunds/{id}"),("PATCH","/api/refunds/{id}"),("DELETE","/api/refunds/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
