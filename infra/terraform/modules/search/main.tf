# search service infrastructure
resource "aws_cloudwatch_log_group" "search" { name = "/souq/search" retention_in_days = 30 }
