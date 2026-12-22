# catalog service infrastructure
resource "aws_cloudwatch_log_group" "catalog" { name = "/souq/catalog" retention_in_days = 30 }
