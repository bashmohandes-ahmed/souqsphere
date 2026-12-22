package souqsphere
// ReviewsClient talks to /api/reviews.
type ReviewsClient struct{ Base string }
func (c ReviewsClient) Path() string { return c.Base + "/api/reviews" }
