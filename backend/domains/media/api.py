ROUTES=[("GET","/api/media"),("POST","/api/media"),("GET","/api/media/{id}"),("PATCH","/api/media/{id}"),("DELETE","/api/media/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
