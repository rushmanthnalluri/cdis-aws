# Portable Prompt for New Laptop / PC

Copy and paste the prompt below to your AI coding assistant on the other laptop after cloning `https://github.com/rushmanthnalluri/cdis-aws`:

---

```text
Clone https://github.com/rushmanthnalluri/cdis-aws and read:
1. chat/CHAT_HISTORY.md (for full context of all 10 AWS Practicals and the SkyDeploy Anchor Project Stage 1 & Stage 2)
2. docs/SkyDeploy_Anchor_Project_Record.docx and docs/AWS_Cloud_Practicals_Record.docx
3. skydeploy-anchor-project/ (docker-compose.yml, backend.hcl, providers.tf, vpc.tf, app.py, service.tf)

Then set up and restore the SkyDeploy Anchor Project (Stage 1 + Stage 2) on this PC inside WSL2 Ubuntu at /root/skydeploy/anchor-project:
1. Verify WSL2 Ubuntu, Docker Desktop (docker ps), Python 3.12+ venv (/root/skydeploy-venv) with awscli, awscli-local (awslocal), terraform, terraform-local (tflocal), localstack CLI, and lstk.
2. Copy all files from skydeploy-anchor-project/ into /root/skydeploy/anchor-project/.
3. Package app.py into bookstash.zip:
   python3 -c 'import zipfile; zipfile.ZipFile("bookstash.zip", "w").write("app.py")'
4. Start PostgreSQL (postgres:16-alpine) & Redis (redis:7-alpine) via `docker compose up -d`, and start LocalStack (`localstack start -d`) with `/var/run/docker.sock` mounted and `public.ecr.aws/lambda/python:3.11` pulled.
5. Create the LocalStack S3 Terraform remote state bucket `s3://skydeploy-tf-state` (`awslocal s3 mb s3://skydeploy-tf-state`).
6. Run `tflocal init -reconfigure -backend-config=backend.hcl` and `tflocal apply -auto-approve` (should provision 29 resources: 24 Stage-1 VPC/subnet/IGW/NAT/route/S3-endpoint resources + 5 Stage-2 security groups, IAM role, Lambda, and Function URL).
7. Verify:
   - `tflocal state list` (30 entries: 1 data source + 29 resources)
   - `awslocal ec2 describe-vpc-endpoints --region us-east-1` (S3 Gateway endpoint attached to 3 route tables)
   - `APP_URL=$(tflocal output -raw app_endpoint)`
   - `curl -s "${APP_URL}health/ready"` -> `{"status": "ready", "postgres": true, "redis": true}`
   - `curl -s "${APP_URL}"` -> `{"service": "bookstash", "path": "/"}`

Note: All real AWS practicals (Practicals 1–10 in docs/AWS_Cloud_Practicals_Record.docx) were already completed and cleaned up on AWS Account 533850701596; do NOT recreate paid AWS resources unless I explicitly ask. Keep everything ready for SkyDeploy Stage 3+.
```
