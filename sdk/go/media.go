package souqsphere
// MediaClient talks to /api/media.
type MediaClient struct{ Base string }
func (c MediaClient) Path() string { return c.Base + "/api/media" }
