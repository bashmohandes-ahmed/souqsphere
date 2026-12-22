# giftcards service infrastructure
resource "aws_cloudwatch_log_group" "giftcards" { name = "/souq/giftcards" retention_in_days = 30 }
