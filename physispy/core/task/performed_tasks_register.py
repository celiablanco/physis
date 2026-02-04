from __future__ import annotations



class PerformedTasksRegister:
    IT_DOESNT_COUNT_ANYMORE = 127

    def __init__(self, number_of_tasks_to_be_registered: int) -> None:
        self.table = [0] * number_of_tasks_to_be_registered

    def clear(self) -> None:
        for i in range(len(self.table)):
            self.table[i] = 0

    def __str__(self) -> str:
        from physispy.core.physis import PHYSIS

        if PHYSIS.environment is None:
            return ""
        tl = PHYSIS.environment.get_task_library()
        lines = []
        for i, count in enumerate(self.table):
            if count != 0:
                count_str = (
                    "as many as possible"
                    if count == self.IT_DOESNT_COUNT_ANYMORE
                    else str(count)
                )
                lines.append(
                    f"#Task {tl.get_task_name_by_id(i)} is performed {count_str} time(s)."
                )
        return "\n".join(lines) + ("\n" if lines else "")
