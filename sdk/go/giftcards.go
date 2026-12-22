package souqsphere
// GiftcardsClient talks to /api/giftcards.
type GiftcardsClient struct{ Base string }
func (c GiftcardsClient) Path() string { return c.Base + "/api/giftcards" }
