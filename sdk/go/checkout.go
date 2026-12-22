package souqsphere
// CheckoutClient talks to /api/checkout.
type CheckoutClient struct{ Base string }
func (c CheckoutClient) Path() string { return c.Base + "/api/checkout" }
