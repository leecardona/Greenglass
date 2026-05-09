# CLAUDE.md

This file provides guidance for Claude Code when working in this repository.

## Project Overview

Greenglass is a **Python-based AWS CDK v2** framework for deploying and governing **AWS IoT Greengrass V2** fleets at enterprise scale. It targets edge, industrial, and hybrid cloud environments with a strong emphasis on DevSecOps, compliance, and repeatability.

## Repository Structure

```
/
├── app.py                                # CDK app entry point — instantiates all stacks
├── cdk.json                              # CDK toolchain configuration
├── requirements.txt                      # CDK runtime dependencies
├── requirements-dev.txt                  # Dev and test dependencies
│
├── stacks/                               # Stack definitions (multi-stack pattern)
│   ├── core_stack.py                     # Foundation: IAM, SSM, shared exports
│   ├── fleet_stack.py                    # Fleet provisioning and Greengrass deployments
│   └── observability_stack.py            # CloudWatch logs, dashboards, alarms
│
├── constructs/                           # Reusable custom CDK constructs
│   └── <construct-name>/                 # One folder per construct (mirrors lambda/ pattern)
│       ├── __init__.py                   # Re-exports the construct class
│       └── construct.py                  # Construct implementation
│
├── lambda/                               # Lambda function source code
│   └── <function-name>/                  # One folder per function
│       ├── handler.py                    # Lambda entrypoint
│       └── requirements.txt              # Function-specific pip dependencies
│
└── tests/
    └── unit/
        └── test_*.py                     # CDK assertion-based unit tests
```

## Adding a New Stack

1. Create `stacks/<name>_stack.py` with a class inheriting from `aws_cdk.Stack`.
2. Accept dependent stacks as constructor arguments for cross-stack references.
3. Instantiate the stack in `app.py`, passing dependencies in order.

## Adding a New Custom Construct

1. Create `constructs/<construct-name>/` directory.
2. Add `construct.py` with a class inheriting from `constructs.Construct`.
3. Add `__init__.py` that re-exports the construct class.
4. Import and use the construct inside the relevant stack.

## Adding a New Lambda Function

1. Create `lambda/<function-name>/` directory.
2. Add `handler.py` with a `handler(event, context)` entrypoint.
3. Add `requirements.txt` for any function-specific dependencies.
4. Wire the Lambda in the appropriate stack or construct:
   ```python
   aws_lambda.Function(
       self, "MyFn",
       runtime=aws_lambda.Runtime.PYTHON_3_12,
       code=aws_lambda.Code.from_asset("lambda/my-function"),
       handler="handler.handler",
   )
   ```

## Development Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt

# Bootstrap CDK (once per account/region)
cdk bootstrap aws://ACCOUNT_ID/REGION
```

## Common Commands

```bash
cdk synth                          # Synthesize CloudFormation templates
cdk diff                           # Show diff vs deployed stacks
cdk deploy --all                   # Deploy all stacks
cdk deploy GreenglassCoreStack     # Deploy a specific stack
python -m pytest                   # Run unit tests
python -m pytest --cov             # Run tests with coverage report
```

## Key Conventions

- **Environments**: Pass `account` and `region` via CDK context: `cdk deploy -c account=123456789012 -c region=us-east-1`.
- **Cross-stack references**: Pass dependent stack instances as constructor arguments; avoid `Fn.import_value` for tightly coupled stacks.
- **Security-first**: IAM roles follow least-privilege. Avoid wildcards in resource ARNs unless unavoidable.
- **No hardcoded secrets**: Use AWS Secrets Manager or SSM Parameter Store; reference via CDK.
- **Naming**: Resources follow `greenglass-<env>-<resource>`. Use CDK `Tags` for fleet-wide labeling.
- **Lambda packaging**: Each function under `lambda/<name>/` is bundled independently via `Code.from_asset`.
- **Construct pattern**: Each construct is self-contained in its own directory, mirroring the `lambda/` layout — one folder, one responsibility.

## License

Apache License 2.0 — see [LICENSE](LICENSE).
