# inventory service infrastructure
resource "aws_cloudwatch_log_group" "inventory" { name = "/souq/inventory" retention_in_days = 30 }
