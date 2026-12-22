package souqsphere
// PricingClient talks to /api/pricing.
type PricingClient struct{ Base string }
func (c PricingClient) Path() string { return c.Base + "/api/pricing" }
