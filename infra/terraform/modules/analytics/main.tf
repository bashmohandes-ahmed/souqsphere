# analytics service infrastructure
resource "aws_cloudwatch_log_group" "analytics" { name = "/souq/analytics" retention_in_days = 30 }
