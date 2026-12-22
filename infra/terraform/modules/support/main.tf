# support service infrastructure
resource "aws_cloudwatch_log_group" "support" { name = "/souq/support" retention_in_days = 30 }
