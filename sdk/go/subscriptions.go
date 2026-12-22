package souqsphere
// SubscriptionsClient talks to /api/subscriptions.
type SubscriptionsClient struct{ Base string }
func (c SubscriptionsClient) Path() string { return c.Base + "/api/subscriptions" }
