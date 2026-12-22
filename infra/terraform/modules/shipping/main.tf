# shipping service infrastructure
resource "aws_cloudwatch_log_group" "shipping" { name = "/souq/shipping" retention_in_days = 30 }
