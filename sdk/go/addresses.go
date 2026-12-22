package souqsphere
// AddressesClient talks to /api/addresses.
type AddressesClient struct{ Base string }
func (c AddressesClient) Path() string { return c.Base + "/api/addresses" }
