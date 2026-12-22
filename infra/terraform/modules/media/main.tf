# media service infrastructure
resource "aws_cloudwatch_log_group" "media" { name = "/souq/media" retention_in_days = 30 }
