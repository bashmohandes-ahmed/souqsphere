export class AuthClient{constructor(http){this.http=http}list(q){return this.http.get("/api/auth",q)}create(b){return this.http.post("/api/auth",b)}get(id){return this.http.get(`/api/auth/${id}`)}}
