# cart service infrastructure
resource "aws_cloudwatch_log_group" "cart" { name = "/souq/cart" retention_in_days = 30 }
