package souqsphere
// WarehousesClient talks to /api/warehouses.
type WarehousesClient struct{ Base string }
func (c WarehousesClient) Path() string { return c.Base + "/api/warehouses" }
