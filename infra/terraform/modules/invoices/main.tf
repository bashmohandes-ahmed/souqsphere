# invoices service infrastructure
resource "aws_cloudwatch_log_group" "invoices" { name = "/souq/invoices" retention_in_days = 30 }
