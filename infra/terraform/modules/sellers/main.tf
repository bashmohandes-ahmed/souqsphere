# sellers service infrastructure
resource "aws_cloudwatch_log_group" "sellers" { name = "/souq/sellers" retention_in_days = 30 }
