from __future__ import annotations

from physispy.core.task.task_adapter import TaskAdapter


class Sort(TaskAdapter):
    def check_activity(self, inp, out) -> bool:
        isfree = [True, True, True]
        for i in range(3):
            for j in range(3):
                if isfree[j] and (inp[j] == out[i]):
                    isfree[j] = False
                    break
        if any(isfree):
            return False
        return (out[1] <= out[2]) and (out[2] <= out[3])

    def get_input_size(self) -> int:
        return 3

    def get_output_size(self) -> int:
        return 3


class Reverse(TaskAdapter):
    def check_activity(self, inp, out) -> bool:
        return (inp[1] == out[2]) and (inp[2] == out[1])

    def get_input_size(self) -> int:
        return 2

    def get_output_size(self) -> int:
        return 2
