import aws_cdk.aws_greengrassv2 as greengrassv2
from constructs import Construct


class GreenglassDeployment(Construct):
    """Reusable construct: Greengrass V2 component deployment targeting a Thing Group."""

    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        *,
        target_arn: str,
        deployment_name: str,
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        self._deployment = greengrassv2.CfnDeployment(
            self,
            "Deployment",
            target_arn=target_arn,
            deployment_name=deployment_name,
            # components={} — add component version mappings here
        )

    @property
    def deployment_id(self) -> str:
        return self._deployment.attr_deployment_id
