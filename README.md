# CDIS AWS Practicals & SkyDeploy Anchor Project

This repository archives the complete chat history, documentation, screenshots, and infrastructure-as-code files from the **CDIS AWS Cloud Infrastructure & DevOps Practicals** and the **SkyDeploy Anchor Project (Stages 1 & 2)**.

## Repository Structure

- **`chat/`**
  - `CHAT_HISTORY.md` — Full sanitized transcript of user & assistant messages (secrets/tokens redacted).
  - `chat_messages.json` — Structured JSON export of the conversation.
- **`docs/`**
  - `AWS_Cloud_Practicals_Record.docx` — Complete record of all 10 AWS Practicals with screenshots.
  - `SkyDeploy_Anchor_Project_Record.docx` — Separate technical record for the SkyDeploy Anchor Project (Phase 0, Shared Responsibility Audit, Stage 1, Stage 2).
- **`skydeploy-anchor-project/`**
  - `docker-compose.yml` — PostgreSQL (`postgres:16-alpine`) & Redis (`redis:7-alpine`).
  - `backend.hcl`, `providers.tf`, `vpc.tf` — Stage-1 S3 remote state + 3-AZ Multi-Tier VPC, NAT Gateways, and S3 Gateway Endpoint.
  - `app.py`, `service.tf` — Stage-2 Security Groups (`sky-alb-sg`, `sky-app-sg`), IAM role, `bookstash` Lambda, Function URL, and `/health/ready` dependency probe.
- **`screenshots/`** — All verification screenshots from AWS Console and WSL2/LocalStack.
- **`PROMPT_FOR_NEW_PC.md`** — Copy-paste prompt to restore this exact environment on another laptop.
