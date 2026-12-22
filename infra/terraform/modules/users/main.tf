# users service infrastructure
resource "aws_cloudwatch_log_group" "users" { name = "/souq/users" retention_in_days = 30 }
