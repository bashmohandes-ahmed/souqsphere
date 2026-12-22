package souqsphere
// AuthClient talks to /api/auth.
type AuthClient struct{ Base string }
func (c AuthClient) Path() string { return c.Base + "/api/auth" }
