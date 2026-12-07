provider "aws" {
  region     = "us-east-1"
  # 1. CRITICAL: Hardcoded AWS Credentials
  access_key = "AKIAIOSFODNN7EXAMPLE"
  secret_key = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
}

# 2. CRITICAL: Publicly Exposed S3 Bucket with Sensitive Data
resource "aws_s3_bucket" "customer_pii_dump" {
  bucket = "prod-customer-pii-backup-public"
  acl    = "public-read-write"
}

# 3. CRITICAL: Wildcard Admin IAM Policy (Full Account Takeover)
resource "aws_iam_policy" "admin_backdoor_policy" {
  name        = "unrestricted-admin-backdoor"
  description = "Grants full administrator privileges to any principal"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action   = "*"
        Effect   = "Allow"
        Resource = "*"
      }
    ]
  })
}

# 4. CRITICAL: Database & SSH Open to the Entire Internet (0.0.0.0/0)
resource "aws_security_group" "open_prod_sg" {
  name        = "allow-all-inbound-prod"
  description = "Allows unrestricted SSH and PostgreSQL access from anywhere"

  ingress {
    from_port   = 0
    to_port     = 65535
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
