ROUTES=[("GET","/api/returns"),("POST","/api/returns"),("GET","/api/returns/{id}"),("PATCH","/api/returns/{id}"),("DELETE","/api/returns/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
