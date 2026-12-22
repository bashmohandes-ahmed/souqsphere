package souqsphere
// CartClient talks to /api/cart.
type CartClient struct{ Base string }
func (c CartClient) Path() string { return c.Base + "/api/cart" }
