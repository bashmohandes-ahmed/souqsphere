# delivery service infrastructure
resource "aws_cloudwatch_log_group" "delivery" { name = "/souq/delivery" retention_in_days = 30 }
