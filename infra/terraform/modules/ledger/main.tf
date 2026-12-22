# ledger service infrastructure
resource "aws_cloudwatch_log_group" "ledger" { name = "/souq/ledger" retention_in_days = 30 }
