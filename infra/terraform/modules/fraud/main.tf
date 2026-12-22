# fraud service infrastructure
resource "aws_cloudwatch_log_group" "fraud" { name = "/souq/fraud" retention_in_days = 30 }
