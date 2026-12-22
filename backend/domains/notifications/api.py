ROUTES=[("GET","/api/notifications"),("POST","/api/notifications"),("GET","/api/notifications/{id}"),("PATCH","/api/notifications/{id}"),("DELETE","/api/notifications/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
