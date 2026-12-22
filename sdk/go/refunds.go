package souqsphere
// RefundsClient talks to /api/refunds.
type RefundsClient struct{ Base string }
func (c RefundsClient) Path() string { return c.Base + "/api/refunds" }
