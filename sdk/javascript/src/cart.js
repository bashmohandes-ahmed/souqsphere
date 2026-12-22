export class CartClient{constructor(http){this.http=http}list(q){return this.http.get("/api/cart",q)}create(b){return this.http.post("/api/cart",b)}get(id){return this.http.get(`/api/cart/${id}`)}}
