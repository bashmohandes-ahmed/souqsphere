# disputes service infrastructure
resource "aws_cloudwatch_log_group" "disputes" { name = "/souq/disputes" retention_in_days = 30 }
