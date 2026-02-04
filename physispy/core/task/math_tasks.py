from __future__ import annotations

from physispy.core.task.task_adapter import TaskAdapter


class Add(TaskAdapter):
    def check_activity(self, inp, out) -> bool:
        return inp[1] + inp[2] == out[1]

    def get_input_size(self) -> int:
        return 2

    def get_output_size(self) -> int:
        return 1


class Add3Args(TaskAdapter):
    def check_activity(self, inp, out) -> bool:
        return inp[1] + inp[2] + inp[3] == out[1]

    def get_input_size(self) -> int:
        return 3

    def get_output_size(self) -> int:
        return 1


class Sub(TaskAdapter):
    def check_activity(self, inp, out) -> bool:
        return inp[1] - inp[2] == out[1]

    def get_input_size(self) -> int:
        return 2

    def get_output_size(self) -> int:
        return 1


class Double(TaskAdapter):
    def check_activity(self, inp, out) -> bool:
        return 2 * inp[1] == out[1]

    def get_input_size(self) -> int:
        return 1

    def get_output_size(self) -> int:
        return 1


class Triple(TaskAdapter):
    def check_activity(self, inp, out) -> bool:
        return 3 * inp[1] == out[1]

    def get_input_size(self) -> int:
        return 1

    def get_output_size(self) -> int:
        return 1


class Square(TaskAdapter):
    def check_activity(self, inp, out) -> bool:
        return (inp[1] > 1) and (inp[1] * inp[1] == out[1])

    def get_input_size(self) -> int:
        return 1

    def get_output_size(self) -> int:
        return 1
