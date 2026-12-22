ROUTES=[("GET","/api/delivery"),("POST","/api/delivery"),("GET","/api/delivery/{id}"),("PATCH","/api/delivery/{id}"),("DELETE","/api/delivery/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
