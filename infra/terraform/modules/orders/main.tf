# orders service infrastructure
resource "aws_cloudwatch_log_group" "orders" { name = "/souq/orders" retention_in_days = 30 }
