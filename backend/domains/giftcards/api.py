ROUTES=[("GET","/api/giftcards"),("POST","/api/giftcards"),("GET","/api/giftcards/{id}"),("PATCH","/api/giftcards/{id}"),("DELETE","/api/giftcards/{id}")]
def register(router,service):
    for m,path in ROUTES: router.add(m,path,service)
