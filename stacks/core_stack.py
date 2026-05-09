import aws_cdk as cdk
import aws_cdk.aws_iam as iam
import aws_cdk.aws_ssm as ssm
from aws_cdk import Stack
from constructs import Construct


class CoreStack(Stack):
    """Foundation stack: shared IAM roles, SSM parameters, and cross-stack exports."""

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Greengrass token exchange role shared across all device stacks
        self.greengrass_role = iam.Role(
            self,
            "GreengrassTokenExchangeRole",
            assumed_by=iam.ServicePrincipal("credentials.iot.amazonaws.com"),
            managed_policies=[
                iam.ManagedPolicy.from_aws_managed_policy_name(
                    "service-role/AWSIoTThingsRegistration"
                )
            ],
        )

        ssm.StringParameter(
            self,
            "GreengrassRoleArnParam",
            parameter_name="/greenglass/core/greengrass-role-arn",
            string_value=self.greengrass_role.role_arn,
        )

        cdk.CfnOutput(self, "GreengrassRoleArn", value=self.greengrass_role.role_arn)
