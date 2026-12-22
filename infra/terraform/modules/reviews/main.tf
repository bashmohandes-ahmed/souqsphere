# reviews service infrastructure
resource "aws_cloudwatch_log_group" "reviews" { name = "/souq/reviews" retention_in_days = 30 }
