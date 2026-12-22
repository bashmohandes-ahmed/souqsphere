# refunds service infrastructure
resource "aws_cloudwatch_log_group" "refunds" { name = "/souq/refunds" retention_in_days = 30 }
