from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.triggers.data_extract_trigger import DataExtractTrigger
from physispy.util.handy_methods import get_long_number_string
from physispy.log import Log


class DominantExtractTrigger(DataExtractTrigger):
    def __init__(self) -> None:
        super().__init__()
        self.dir = ""
        self.population = None

    def set_parameters(self, params) -> None:
        self.dir = Configuration.get_physis_home() + "/" + next(params)

    def execute(self) -> None:
        try:
            from physispy.core.physis import PHYSIS

            if self.population is None:
                self.population = PHYSIS.get_instance().get_population()
            max_count = 0
            genotypes = {}
            dom = None
            it = self.population.get_all_organism()
            while it.has_next():
                org = it.next()
                if org.is_alive():
                    g = org.get_genome()
                    if g in genotypes:
                        genotypes[g] += 1
                        if genotypes[g] > max_count:
                            max_count = genotypes[g]
                            dom = org
                    else:
                        genotypes[g] = 1
            filename = (
                self.dir
                + "/dom_"
                + get_long_number_string(PHYSIS.get_instance().get_update_count(), 10)
                + "_"
                + str(hash(dom.get_genome()))
            )
            with open(filename, "w") as f:
                f.write(f"# Frequency: {genotypes[dom.get_genome()]}\n")
                f.write(str(dom))
        except Exception as exc:
            Log.error(exc)
        if self.is_periodical:
            self.adjust_periodical_schedule()

    def __str__(self) -> str:
        return f"Extract dominant organism to directory {self.dir}."
