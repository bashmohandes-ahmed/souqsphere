ROUTES=[("GET","/api/reviews"),("POST","/api/reviews"),("GET","/api/reviews/{id}"),("PATCH","/api/reviews/{id}"),("DELETE","/api/reviews/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
