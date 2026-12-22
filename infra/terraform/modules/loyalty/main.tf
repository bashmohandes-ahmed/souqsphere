# loyalty service infrastructure
resource "aws_cloudwatch_log_group" "loyalty" { name = "/souq/loyalty" retention_in_days = 30 }
