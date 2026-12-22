package souqsphere
// AdsClient talks to /api/ads.
type AdsClient struct{ Base string }
func (c AdsClient) Path() string { return c.Base + "/api/ads" }
