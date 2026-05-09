import aws_cdk.aws_iot as iot
from constructs import Construct


class GreenglassFleet(Construct):
    """Reusable construct: IoT Thing Group representing a Greengrass device fleet."""

    def __init__(
        self, scope: Construct, construct_id: str, *, fleet_name: str, **kwargs
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        self._thing_group = iot.CfnThingGroup(
            self,
            "ThingGroup",
            thing_group_name=fleet_name,
        )

    @property
    def thing_group_arn(self) -> str:
        return self._thing_group.attr_arn
