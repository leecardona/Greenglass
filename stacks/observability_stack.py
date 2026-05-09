import aws_cdk.aws_logs as logs
from aws_cdk import Stack
from constructs import Construct

from stacks.core_stack import CoreStack


class ObservabilityStack(Stack):
    """CloudWatch log groups, dashboards, and alarms for fleet monitoring."""

    def __init__(
        self, scope: Construct, construct_id: str, core: CoreStack, **kwargs
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        self._core = core

        logs.LogGroup(
            self,
            "GreenglassFleetLogs",
            log_group_name="/greenglass/fleet",
            retention=logs.RetentionDays.THREE_MONTHS,
        )
