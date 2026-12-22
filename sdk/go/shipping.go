package souqsphere
// ShippingClient talks to /api/shipping.
type ShippingClient struct{ Base string }
func (c ShippingClient) Path() string { return c.Base + "/api/shipping" }
