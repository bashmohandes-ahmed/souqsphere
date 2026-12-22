package souqsphere
// WishlistClient talks to /api/wishlist.
type WishlistClient struct{ Base string }
func (c WishlistClient) Path() string { return c.Base + "/api/wishlist" }
