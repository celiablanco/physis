from __future__ import annotations

from physispy.core.triggers.environment_trigger import EnvironmentTrigger


class DisasterTrigger(EnvironmentTrigger):
    def __init__(self) -> None:
        super().__init__()
        self.percentage = 0.0
        self.is_regionkill = False
        self.type = ""

    def set_parameters(self, params) -> None:
        self.percentage = float(next(params))
        self.type = next(params)
        if self.type == "region":
            self.is_regionkill = True
        elif self.type == "scattered":
            self.is_regionkill = False
        from physispy.core.physis import PHYSIS

        self.environment = PHYSIS.environment

    def execute(self) -> None:
        if self.is_regionkill:
            it = self.environment.get_life_space().get_region(self.percentage)
        else:
            it = self.environment.get_life_space().get_some_organisms(self.percentage)
        while it.has_next():
            org = it.next()
            if org.is_alive():
                org.kill()
        if self.is_periodical:
            self.adjust_periodical_schedule()

    def __str__(self) -> str:
        return f"Disaster - killing organisms. Method: {self.type} Death percentage: {self.percentage}"
