ROUTES=[("GET","/api/checkout"),("POST","/api/checkout"),("GET","/api/checkout/{id}"),("PATCH","/api/checkout/{id}"),("DELETE","/api/checkout/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
