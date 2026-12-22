package souqsphere
// DeliveryClient talks to /api/delivery.
type DeliveryClient struct{ Base string }
func (c DeliveryClient) Path() string { return c.Base + "/api/delivery" }
