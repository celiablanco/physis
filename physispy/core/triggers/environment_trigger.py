from __future__ import annotations

from physispy.core.triggers.trigger_impl import TriggerImpl


class EnvironmentTrigger(TriggerImpl):
    def __init__(self) -> None:
        super().__init__()
        self.environment = None
