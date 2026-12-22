# tax service infrastructure
resource "aws_cloudwatch_log_group" "tax" { name = "/souq/tax" retention_in_days = 30 }
