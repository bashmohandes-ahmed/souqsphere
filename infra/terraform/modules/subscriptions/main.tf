# subscriptions service infrastructure
resource "aws_cloudwatch_log_group" "subscriptions" { name = "/souq/subscriptions" retention_in_days = 30 }
