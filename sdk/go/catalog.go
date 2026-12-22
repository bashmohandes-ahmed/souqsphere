package souqsphere
// CatalogClient talks to /api/catalog.
type CatalogClient struct{ Base string }
func (c CatalogClient) Path() string { return c.Base + "/api/catalog" }
