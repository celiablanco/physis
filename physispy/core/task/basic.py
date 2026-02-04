from __future__ import annotations

from physispy.core.task.task_adapter import TaskAdapter


class Echo(TaskAdapter):
    def check_activity(self, inp, out) -> bool:
        return inp[1] == out[1]

    def get_input_size(self) -> int:
        return 1

    def get_output_size(self) -> int:
        return 1


class Get(TaskAdapter):
    def check_activity(self, inp, out) -> bool:
        return True

    def get_input_size(self) -> int:
        return 1

    def get_output_size(self) -> int:
        return 0

    def should_be_cleared(self) -> bool:
        return False


class Put(TaskAdapter):
    def check_activity(self, inp, out) -> bool:
        return True

    def get_input_size(self) -> int:
        return 0

    def get_output_size(self) -> int:
        return 1
