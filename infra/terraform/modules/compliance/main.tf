# compliance service infrastructure
resource "aws_cloudwatch_log_group" "compliance" { name = "/souq/compliance" retention_in_days = 30 }
