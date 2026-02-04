from __future__ import annotations

from physispy.core.statistics.statistics_impl import StatisticsImpl
from physispy.log import Log


class StatisticsFactory:
    @staticmethod
    def get_statistics(pop):
        try:
            Log.status("Creating statistics...")
            return StatisticsImpl(pop)
        except Exception:
            Log.error("Couldn't create statistics")
            return StatisticsImpl(pop)
