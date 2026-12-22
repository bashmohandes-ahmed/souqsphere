package souqsphere
// ComplianceClient talks to /api/compliance.
type ComplianceClient struct{ Base string }
func (c ComplianceClient) Path() string { return c.Base + "/api/compliance" }
