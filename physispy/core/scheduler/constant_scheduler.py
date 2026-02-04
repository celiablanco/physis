from __future__ import annotations

from physispy.core.scheduler.scheduler import Scheduler
from physispy.log import Log


class ConstantScheduler(Scheduler):
    def __init__(self) -> None:
        self.orgs = None

    def schedule_update(self, average: int) -> None:
        try:
            self.orgs.reset()
            while self.orgs.has_next():
                digorg = self.orgs.next()
                if digorg.is_alive():
                    digorg.update(average)
        except Exception as exc:
            Log.error(f"{exc} in ConstantScheduler")

    def fill_with_organisms(self, orgs) -> None:
        self.orgs = orgs
