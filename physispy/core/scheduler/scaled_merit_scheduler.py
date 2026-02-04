from __future__ import annotations

from physispy.core.scheduler.scheduler import Scheduler


class ScaledMeritScheduler(Scheduler):
    def __init__(self) -> None:
        self.orgs = None

    def schedule_update(self, average: int) -> None:
        from physispy.core.physis import PHYSIS

        population_average = PHYSIS.get_instance().get_population().get_average_merit()
        ratio = average / (1.0 if population_average < 1.0 else population_average)
        self.orgs.reset()
        while self.orgs.has_next():
            digorg = self.orgs.next()
            if digorg.is_alive():
                digorg.update(int((digorg.get_merit() * ratio) + 0.999999))

    def fill_with_organisms(self, orgs) -> None:
        self.orgs = orgs
