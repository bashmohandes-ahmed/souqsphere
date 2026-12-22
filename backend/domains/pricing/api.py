ROUTES=[("GET","/api/pricing"),("POST","/api/pricing"),("GET","/api/pricing/{id}"),("PATCH","/api/pricing/{id}"),("DELETE","/api/pricing/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
