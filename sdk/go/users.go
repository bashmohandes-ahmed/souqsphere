package souqsphere
// UsersClient talks to /api/users.
type UsersClient struct{ Base string }
func (c UsersClient) Path() string { return c.Base + "/api/users" }
