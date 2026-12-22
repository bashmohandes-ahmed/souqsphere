# addresses service infrastructure
resource "aws_cloudwatch_log_group" "addresses" { name = "/souq/addresses" retention_in_days = 30 }
