# recommendations service infrastructure
resource "aws_cloudwatch_log_group" "recommendations" { name = "/souq/recommendations" retention_in_days = 30 }
