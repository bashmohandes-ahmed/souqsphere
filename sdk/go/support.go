package souqsphere
// SupportClient talks to /api/support.
type SupportClient struct{ Base string }
func (c SupportClient) Path() string { return c.Base + "/api/support" }
