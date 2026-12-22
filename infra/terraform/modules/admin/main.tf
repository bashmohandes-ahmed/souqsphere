# admin service infrastructure
resource "aws_cloudwatch_log_group" "admin" { name = "/souq/admin" retention_in_days = 30 }
