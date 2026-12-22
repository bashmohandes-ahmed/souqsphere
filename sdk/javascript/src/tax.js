export class TaxClient{constructor(http){this.http=http}list(q){return this.http.get("/api/tax",q)}create(b){return this.http.post("/api/tax",b)}get(id){return this.http.get(`/api/tax/${id}`)}}
