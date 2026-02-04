from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.genotype.genetic_snapshot import GeneticSnapshot
from physispy.core.triggers.data_extract_trigger import DataExtractTrigger
from physispy.log import Log


class GeneticSnapshotTrigger(DataExtractTrigger):
    def __init__(self) -> None:
        super().__init__()
        self.filename = ""
        self.snapshot = None

    def set_parameters(self, params) -> None:
        self.filename = Configuration.get_physis_home() + next(params)
        try:
            with open(self.filename, "w"):
                pass
        except Exception:
            pass
        from physispy.core.physis import PHYSIS

        self.snapshot = GeneticSnapshot(PHYSIS.get_instance().get_population().get_all_organism())

    def execute(self) -> None:
        try:
            self.snapshot.take_a_snapshot()
            with open(self.filename, "a") as f:
                f.write(str(self.snapshot.get_dominant_fitness()) + "\n")
            if self.is_periodical:
                self.adjust_periodical_schedule()
        except Exception as exc:
            Log.error(exc)

    def __str__(self) -> str:
        return f"GeneticSnapshotTrigger: writes information to file{self.filename}"
