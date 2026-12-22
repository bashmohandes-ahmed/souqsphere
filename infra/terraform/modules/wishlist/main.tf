# wishlist service infrastructure
resource "aws_cloudwatch_log_group" "wishlist" { name = "/souq/wishlist" retention_in_days = 30 }
