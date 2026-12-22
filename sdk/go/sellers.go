package souqsphere
// SellersClient talks to /api/sellers.
type SellersClient struct{ Base string }
func (c SellersClient) Path() string { return c.Base + "/api/sellers" }
