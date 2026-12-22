# checkout service infrastructure
resource "aws_cloudwatch_log_group" "checkout" { name = "/souq/checkout" retention_in_days = 30 }
