#!/usr/bin/env python3
import aws_cdk as cdk

from stacks.core_stack import CoreStack
from stacks.fleet_stack import FleetStack
from stacks.observability_stack import ObservabilityStack

app = cdk.App()

env = cdk.Environment(
    account=app.node.try_get_context("account"),
    region=app.node.try_get_context("region"),
)

core = CoreStack(app, "GreenglassCoreStack", env=env)
FleetStack(app, "GreenglassFleetStack", core=core, env=env)
ObservabilityStack(app, "GreenglassObservabilityStack", core=core, env=env)

app.synth()
