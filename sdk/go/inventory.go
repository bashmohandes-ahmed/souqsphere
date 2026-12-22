package souqsphere
// InventoryClient talks to /api/inventory.
type InventoryClient struct{ Base string }
func (c InventoryClient) Path() string { return c.Base + "/api/inventory" }
