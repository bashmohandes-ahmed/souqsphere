package souqsphere
// ReturnsClient talks to /api/returns.
type ReturnsClient struct{ Base string }
func (c ReturnsClient) Path() string { return c.Base + "/api/returns" }
