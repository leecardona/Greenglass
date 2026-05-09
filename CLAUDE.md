# CLAUDE.md

This file provides guidance for Claude Code when working in this repository.

## Project Overview

Greenglass is a **Python-based AWS CDK** framework for deploying and governing **AWS IoT Greengrass V2** fleets at enterprise scale. It targets edge, industrial, and hybrid cloud environments with a strong emphasis on DevSecOps, compliance, and repeatability.

## Repository Structure

```
/                  # Root — CDK app entry point and project config
LICENSE            # Apache 2.0
README.md          # Project overview
CLAUDE.md          # This file
```

> As the project grows, update this section to reflect the actual directory layout (stacks, constructs, components, tests, etc.).

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.x |
| IaC framework | AWS CDK v2 (Python) |
| Target service | AWS IoT Greengrass V2 |
| Supporting AWS services | IoT Core, IAM, SSM, CloudWatch |
| Package manager | pip / requirements.txt or pyproject.toml |

## Development Setup

```bash
# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Bootstrap CDK (first time per account/region)
cdk bootstrap aws://ACCOUNT_ID/REGION
```

## Common Commands

```bash
cdk synth          # Synthesize CloudFormation templates
cdk diff           # Show infrastructure diff vs deployed stack
cdk deploy         # Deploy stack(s)
cdk destroy        # Tear down stack(s)
python -m pytest   # Run tests
```

## Key Conventions

- **Environments**: Dev / Test / Prod are distinct CDK environments; use context variables or config files to differentiate.
- **Security-first**: IAM roles follow least-privilege; avoid wildcards in policies.
- **No hardcoded secrets**: Use AWS Secrets Manager or SSM Parameter Store for credentials and config values.
- **Naming**: Follow `greenglass-<env>-<resource>` naming patterns for AWS resources.
- **Constructs**: Reusable patterns live in a dedicated constructs directory; prefer composition over inheritance.

## License

Apache License 2.0 — see [LICENSE](LICENSE).
