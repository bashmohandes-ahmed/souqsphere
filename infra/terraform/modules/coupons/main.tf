# coupons service infrastructure
resource "aws_cloudwatch_log_group" "coupons" { name = "/souq/coupons" retention_in_days = 30 }
