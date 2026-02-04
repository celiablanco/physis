from __future__ import annotations

from physispy.core.triggers.trigger import Trigger


class TriggerImpl(Trigger):
    def __init__(self) -> None:
        self.is_periodical = False
        self.start = 0
        self.end = 0
        self.step = 0
        self.next = 0

    def should_be_removed(self) -> bool:
        return (not self.is_periodical) or (self.next > self.end)

    def should_be_executed(self, update_count: int) -> bool:
        return update_count == self.next

    def execute(self) -> None:
        return

    def adjust_periodical_schedule(self) -> None:
        self.next += self.step

    def initialize(self, params) -> None:
        type_token = next(params)
        if type_token == "periodical":
            self.is_periodical = True
        if type_token == "simple":
            self.is_periodical = False

        if self.is_periodical:
            self.start = int(next(params))
            self.end = int(next(params))
            self.step = int(next(params))
        else:
            self.start = int(next(params))
        self.next = self.start
        self.set_parameters(params)

    def set_parameters(self, params) -> None:
        return
