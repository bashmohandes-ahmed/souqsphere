# ads service infrastructure
resource "aws_cloudwatch_log_group" "ads" { name = "/souq/ads" retention_in_days = 30 }
