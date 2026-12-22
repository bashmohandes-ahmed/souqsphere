package souqsphere
// LedgerClient talks to /api/ledger.
type LedgerClient struct{ Base string }
func (c LedgerClient) Path() string { return c.Base + "/api/ledger" }
