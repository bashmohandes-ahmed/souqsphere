package souqsphere
// TaxClient talks to /api/tax.
type TaxClient struct{ Base string }
func (c TaxClient) Path() string { return c.Base + "/api/tax" }
