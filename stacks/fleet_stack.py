from aws_cdk import Stack
from constructs import Construct

from stacks.core_stack import CoreStack


class FleetStack(Stack):
    """Fleet provisioning, IoT Thing Groups, and Greengrass V2 deployment stack."""

    def __init__(
        self, scope: Construct, construct_id: str, core: CoreStack, **kwargs
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        self._core = core

        # Add fleet resources here.
        # Reference shared resources via self._core.<attribute>.
        # Example:
        #   from constructs.greengrass_fleet import GreenglassFleet
        #   GreenglassFleet(self, "ProdFleet", fleet_name="greenglass-prod")
