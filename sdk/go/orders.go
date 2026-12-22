package souqsphere
// OrdersClient talks to /api/orders.
type OrdersClient struct{ Base string }
func (c OrdersClient) Path() string { return c.Base + "/api/orders" }
