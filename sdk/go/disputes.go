package souqsphere
// DisputesClient talks to /api/disputes.
type DisputesClient struct{ Base string }
func (c DisputesClient) Path() string { return c.Base + "/api/disputes" }
