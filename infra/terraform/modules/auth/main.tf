# auth service infrastructure
resource "aws_cloudwatch_log_group" "auth" { name = "/souq/auth" retention_in_days = 30 }
