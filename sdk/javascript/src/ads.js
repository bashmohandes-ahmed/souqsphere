export class AdsClient{constructor(http){this.http=http}list(q){return this.http.get("/api/ads",q)}create(b){return this.http.post("/api/ads",b)}get(id){return this.http.get(`/api/ads/${id}`)}}
