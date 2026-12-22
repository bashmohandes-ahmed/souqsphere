package souqsphere
// CouponsClient talks to /api/coupons.
type CouponsClient struct{ Base string }
func (c CouponsClient) Path() string { return c.Base + "/api/coupons" }
