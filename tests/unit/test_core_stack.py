import aws_cdk as cdk
from aws_cdk.assertions import Template

from stacks.core_stack import CoreStack


def test_core_stack_creates_greengrass_role():
    app = cdk.App()
    stack = CoreStack(app, "TestCoreStack")
    template = Template.from_stack(stack)

    template.has_resource_properties(
        "AWS::IAM::Role",
        {
            "AssumeRolePolicyDocument": {
                "Statement": [
                    {
                        "Effect": "Allow",
                        "Principal": {"Service": "credentials.iot.amazonaws.com"},
                        "Action": "sts:AssumeRole",
                    }
                ]
            }
        },
    )


def test_core_stack_creates_ssm_parameter():
    app = cdk.App()
    stack = CoreStack(app, "TestCoreStack")
    template = Template.from_stack(stack)

    template.has_resource_properties(
        "AWS::SSM::Parameter",
        {"Name": "/greenglass/core/greengrass-role-arn", "Type": "String"},
    )
