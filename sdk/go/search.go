package souqsphere
// SearchClient talks to /api/search.
type SearchClient struct{ Base string }
func (c SearchClient) Path() string { return c.Base + "/api/search" }
