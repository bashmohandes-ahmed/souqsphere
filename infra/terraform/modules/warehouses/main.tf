# warehouses service infrastructure
resource "aws_cloudwatch_log_group" "warehouses" { name = "/souq/warehouses" retention_in_days = 30 }
