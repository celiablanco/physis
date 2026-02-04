from __future__ import annotations


class Scheduler:
    def schedule_update(self, average: int) -> None:
        raise NotImplementedError

    def fill_with_organisms(self, orgs) -> None:
        raise NotImplementedError
