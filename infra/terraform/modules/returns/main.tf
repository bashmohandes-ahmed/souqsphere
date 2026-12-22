# returns service infrastructure
resource "aws_cloudwatch_log_group" "returns" { name = "/souq/returns" retention_in_days = 30 }
