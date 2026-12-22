# notifications service infrastructure
resource "aws_cloudwatch_log_group" "notifications" { name = "/souq/notifications" retention_in_days = 30 }
