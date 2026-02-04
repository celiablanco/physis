from __future__ import annotations

from physispy.core.task.task import Task


class TaskAdapter(Task):
    def __init__(self) -> None:
        self.counter = 0
        self.meritmultipliers = []
        self.id = 0

    def set_merit_multipliers(self, meritms) -> None:
        self.meritmultipliers = list(meritms)

    def get_merit_multiplier(self, nth: int) -> float:
        return self.meritmultipliers[nth]

    def check_activity(self, _in, _out) -> bool:
        return False

    def get_input_size(self) -> int:
        return 0

    def get_output_size(self) -> int:
        return 0

    def get_number_of_rewarded_performs(self) -> int:
        return len(self.meritmultipliers)

    def change_bonuses(self, multiplier: float) -> None:
        for i in range(len(self.meritmultipliers)):
            self.meritmultipliers[i] = self.meritmultipliers[i] + (
                (self.meritmultipliers[i] - 1.0) * multiplier
            )

    def should_be_cleared(self) -> bool:
        return True

    def increase_counter(self) -> None:
        self.counter += 1

    def get_counter(self) -> int:
        return self.counter

    def get_name(self) -> str:
        return self.__class__.__name__

    def get_id(self) -> int:
        return self.id

    def set_id(self, task_id: int) -> None:
        self.id = task_id

    def __str__(self) -> str:
        parts = [self.get_name()] + [str(x) for x in self.meritmultipliers]
        return " ".join(parts)
