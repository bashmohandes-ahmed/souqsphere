package souqsphere
// InvoicesClient talks to /api/invoices.
type InvoicesClient struct{ Base string }
func (c InvoicesClient) Path() string { return c.Base + "/api/invoices" }
