package souqsphere
// NotificationsClient talks to /api/notifications.
type NotificationsClient struct{ Base string }
func (c NotificationsClient) Path() string { return c.Base + "/api/notifications" }
