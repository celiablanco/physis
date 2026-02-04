from __future__ import annotations

from typing import Dict, List

from physispy.core.config import Configuration
from physispy.core.task.task_factory import TaskFactory
from physispy.log import Log


class TaskLibrary:
    def __init__(self) -> None:
        self.alltasks: List = []
        self.groups_by_names: Dict[str, List] = {}
        self.task_lookup_table = None

    def build_library(self, taskfilename: str) -> None:
        try:
            with open(taskfilename, "r") as f:
                lines = f.read().splitlines()

            temp: Dict[str, List] = {}
            max_input_size = 0
            max_output_size = 0

            for line in lines:
                if not line or line.startswith("#"):
                    continue
                tokens = line.split()
                groupname = tokens[0]
                taskname = tokens[1]
                task = TaskFactory.get_task(groupname, taskname)
                if task is None:
                    continue
                self.alltasks.append(task)
                max_input_size = max(max_input_size, task.get_input_size())
                max_output_size = max(max_output_size, task.get_output_size())

                bonuses = [float(t) for t in tokens[2:]]
                task.set_merit_multipliers(bonuses)

                temp.setdefault(groupname, []).append(task)

            if len(self.alltasks) > Configuration.get_max_number_of_tasks():
                Configuration.set_max_number_of_tasks(len(self.alltasks))
                Log.status("Reset by Tasklibrary. No task insert is possible in the future!")

            for key, tasks in temp.items():
                self.groups_by_names[key] = tasks

            max_task_size = max(max_input_size + 1, max_output_size + 1)
            self.task_lookup_table = [[None for _ in range(max_task_size)] for _ in range(max_task_size)]
            Configuration.set_max_task_size(max_task_size - 1)

            for i in range(max_task_size):
                for j in range(max_task_size):
                    tmp = [t for t in self.alltasks if t.get_input_size() == i and t.get_output_size() == j]
                    if tmp:
                        self.task_lookup_table[i][j] = tmp
        except Exception as exc:
            Log.error(exc)

    def get_task_groups(self):
        return list(self.groups_by_names.values())

    def get_tasks_from_group(self, groupname: str):
        return self.groups_by_names.get(groupname, [])

    def check_io_activity(self, metabolism, performed_tasks) -> float:
        meritmultiplier = 1
        tasks = self.task_lookup_table[metabolism.get_input_size()][metabolism.get_output_size()]
        if not tasks:
            return meritmultiplier

        inputs = metabolism.get_inputs()
        outputs = metabolism.get_outputs()

        for task in tasks:
            if task.check_activity(inputs, outputs):
                task.increase_counter()
                task_id = task.get_id()
                counter = performed_tasks.table[task_id]
                if counter == 0:
                    meritmultiplier = task.get_merit_multiplier(counter)
                    performed_tasks.table[task_id] += 1
                else:
                    if counter >= task.get_number_of_rewarded_performs():
                        performed_tasks.table[task_id] = performed_tasks.IT_DOESNT_COUNT_ANYMORE
                    else:
                        meritmultiplier = task.get_merit_multiplier(counter)
                        performed_tasks.table[task_id] += 1
                if task.should_be_cleared():
                    metabolism.clear()
                return meritmultiplier

        return meritmultiplier

    def get_task_name_by_id(self, task_id: int) -> str:
        return self.alltasks[task_id].get_name()

    def change_bonuses_globally(self, percent: int) -> None:
        Log.status(f"Changing task bonuses by {percent} percent")
        multiplier = percent / 100.0
        for t in self.alltasks:
            t.change_bonuses(multiplier)
            Log.status(str(t))

    def __str__(self) -> str:
        lines = []
        for groupname, tasks in self.groups_by_names.items():
            lines.append(f"TASKGROUP {groupname}")
            for t in tasks:
                lines.append(f"Task {t.get_name()} was performed {t.get_counter()}")
        return "\n".join(lines)
