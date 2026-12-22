package souqsphere
// PaymentsClient talks to /api/payments.
type PaymentsClient struct{ Base string }
func (c PaymentsClient) Path() string { return c.Base + "/api/payments" }
