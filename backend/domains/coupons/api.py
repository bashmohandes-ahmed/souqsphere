ROUTES=[("GET","/api/coupons"),("POST","/api/coupons"),("GET","/api/coupons/{id}"),("PATCH","/api/coupons/{id}"),("DELETE","/api/coupons/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
