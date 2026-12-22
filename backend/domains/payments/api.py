ROUTES=[("GET","/api/payments"),("POST","/api/payments"),("GET","/api/payments/{id}"),("PATCH","/api/payments/{id}"),("DELETE","/api/payments/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
