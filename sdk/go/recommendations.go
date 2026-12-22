package souqsphere
// RecommendationsClient talks to /api/recommendations.
type RecommendationsClient struct{ Base string }
func (c RecommendationsClient) Path() string { return c.Base + "/api/recommendations" }
