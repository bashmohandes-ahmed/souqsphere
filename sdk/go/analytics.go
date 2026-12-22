package souqsphere
// AnalyticsClient talks to /api/analytics.
type AnalyticsClient struct{ Base string }
func (c AnalyticsClient) Path() string { return c.Base + "/api/analytics" }
