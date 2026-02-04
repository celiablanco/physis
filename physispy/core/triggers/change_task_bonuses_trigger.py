from __future__ import annotations

from physispy.core.triggers.environment_trigger import EnvironmentTrigger


class ChangeTaskBonusesTrigger(EnvironmentTrigger):
    def __init__(self) -> None:
        super().__init__()
        self.percent = 0

    def set_parameters(self, params) -> None:
        self.percent = int(next(params))
        from physispy.core.physis import PHYSIS

        self.environment = PHYSIS.environment

    def execute(self) -> None:
        self.environment.get_task_library().change_bonuses_globally(self.percent)
        if self.is_periodical:
            self.adjust_periodical_schedule()

    def __str__(self) -> str:
        return f"Changing task bonuses{self.percent}"
