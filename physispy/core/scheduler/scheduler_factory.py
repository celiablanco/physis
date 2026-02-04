from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.scheduler.constant_scheduler import ConstantScheduler
from physispy.core.scheduler.merit_scheduler import MeritScheduler
from physispy.core.scheduler.scaled_merit_scheduler import ScaledMeritScheduler
from physispy.core.scheduler.parallel_scheduler import ParallelScheduler
from physispy.log import Log


class SchedulerFactory:
    SCHEDULER_CLASS_NAME = "scheduler_class_name"

    @staticmethod
    def get_scheduler():
        scheduler_class = Configuration.get_property(SchedulerFactory.SCHEDULER_CLASS_NAME)
        Log.status("Trying to create scheduler...")
        if scheduler_class == "physis.core.scheduler.ConstantScheduler":
            sched = ConstantScheduler()
        elif scheduler_class == "physis.core.scheduler.MeritScheduler":
            sched = MeritScheduler()
        elif scheduler_class == "physis.core.scheduler.ScaledMeritScheduler":
            sched = ScaledMeritScheduler()
        elif scheduler_class == "physis.core.scheduler.ParallelScheduler":
            sched = ParallelScheduler()
        else:
            Log.error(f"Scheduler class not found: {scheduler_class}")
            sched = ScaledMeritScheduler()
        Log.status(f"SCHEDULER: {scheduler_class}")
        return sched
