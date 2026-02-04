from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.triggers.data_extract_trigger import DataExtractTrigger
from physispy.log import Log


class OrganismExtractTrigger(DataExtractTrigger):
    MAX_FITNESS = "max_fitness"
    MAX_MERIT = "max_merit"
    MAX_AGE = "max_age"

    def __init__(self) -> None:
        super().__init__()
        self.type = ""
        self.dir = ""
        self.population = None

    def set_parameters(self, params) -> None:
        self.type = next(params)
        self.dir = Configuration.get_physis_home() + "/" + next(params)

    def execute(self) -> None:
        try:
            from physispy.core.physis import PHYSIS

            if self.population is None:
                self.population = PHYSIS.get_instance().get_population()
            file_label = ""
            dorg = None
            if self.MAX_FITNESS == self.type:
                file_label = self.MAX_FITNESS
                dorg = self.population.get_max_fitness_organism()
            elif self.MAX_MERIT == self.type:
                file_label = self.MAX_MERIT
                dorg = self.population.get_max_merit_organism()
            elif self.MAX_AGE == self.type:
                file_label = self.MAX_AGE
                dorg = self.population.get_max_age_organism()
            filename = f"{self.dir}/{PHYSIS.get_instance().get_update_count()}_{file_label}"
            with open(filename, "w") as f:
                f.write(str(dorg))
        except Exception as exc:
            Log.error(exc)
        if self.is_periodical:
            self.adjust_periodical_schedule()

    def __str__(self) -> str:
        return f"Extract {self.type} organism to directory {self.dir}."
