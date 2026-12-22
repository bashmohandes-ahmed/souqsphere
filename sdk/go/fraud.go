package souqsphere
// FraudClient talks to /api/fraud.
type FraudClient struct{ Base string }
func (c FraudClient) Path() string { return c.Base + "/api/fraud" }
