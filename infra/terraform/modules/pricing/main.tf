# pricing service infrastructure
resource "aws_cloudwatch_log_group" "pricing" { name = "/souq/pricing" retention_in_days = 30 }
