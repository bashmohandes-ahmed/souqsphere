# payments service infrastructure
resource "aws_cloudwatch_log_group" "payments" { name = "/souq/payments" retention_in_days = 30 }
