ROUTES=[("GET","/api/subscriptions"),("POST","/api/subscriptions"),("GET","/api/subscriptions/{id}"),("PATCH","/api/subscriptions/{id}"),("DELETE","/api/subscriptions/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
