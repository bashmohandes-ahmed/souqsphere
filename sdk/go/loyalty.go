package souqsphere
// LoyaltyClient talks to /api/loyalty.
type LoyaltyClient struct{ Base string }
func (c LoyaltyClient) Path() string { return c.Base + "/api/loyalty" }
