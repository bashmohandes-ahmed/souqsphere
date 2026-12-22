ROUTES=[("GET","/api/invoices"),("POST","/api/invoices"),("GET","/api/invoices/{id}"),("PATCH","/api/invoices/{id}"),("DELETE","/api/invoices/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
