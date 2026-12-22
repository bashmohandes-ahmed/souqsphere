package souqsphere
// AdminClient talks to /api/admin.
type AdminClient struct{ Base string }
func (c AdminClient) Path() string { return c.Base + "/api/admin" }
