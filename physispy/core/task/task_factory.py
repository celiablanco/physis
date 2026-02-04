from __future__ import annotations

from physispy.core.task.advanced import Reverse, Sort
from physispy.core.task.basic import Echo, Get, Put
from physispy.core.task.math_tasks import Add, Add3Args, Double, Square, Sub, Triple
from physispy.log import Log


class TaskFactory:
    id_generator = 0

    @staticmethod
    def get_task(groupname: str, taskname: str):
        task = None
        try:
            if groupname == "basic":
                task = {"Echo": Echo, "Get": Get, "Put": Put}[taskname]()
            elif groupname == "math":
                task = {
                    "Add": Add,
                    "Add3Args": Add3Args,
                    "Sub": Sub,
                    "Double": Double,
                    "Triple": Triple,
                    "Square": Square,
                }[taskname]()
            elif groupname == "advanced":
                task = {"Sort": Sort, "Reverse": Reverse}[taskname]()
            else:
                Log.error(f"Task class not found: {groupname}.{taskname}")
                return None
            task.set_id(TaskFactory.id_generator)
            TaskFactory.id_generator += 1
            return task
        except KeyError:
            Log.error(f"Task class not found: {groupname}.{taskname}")
            return None
