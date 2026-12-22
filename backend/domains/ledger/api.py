ROUTES=[("GET","/api/ledger"),("POST","/api/ledger"),("GET","/api/ledger/{id}"),("PATCH","/api/ledger/{id}"),("DELETE","/api/ledger/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
