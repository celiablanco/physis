from __future__ import annotations

from threading import Thread

from physispy.core.config import Configuration
from physispy.core.environment_impl import EnvironmentImpl
from physispy.core.population import Population
from physispy.core.statistics.statistics_factory import StatisticsFactory
from physispy.core.triggers.triggers import Triggers
from physispy.core.virtualmachine.genetic_code_tape_factory import GeneticCodeTapeFactory
from physispy.core.virtualmachine.instruction_set import InstructionSet
from physispy.log import Log


class PHYSIS(Thread):
    environment = None
    _instance = None
    _config_file = ""

    def __init__(self, config_file: str) -> None:
        super().__init__()
        Log.status("PHYSIS core system is starting...")
        Configuration.init(config_file)
        PHYSIS.environment = EnvironmentImpl()
        InstructionSet.get_instance(rng=PHYSIS.environment.get_randomness())
        GeneticCodeTapeFactory.init()
        self.population = Population()
        self.statistics = StatisticsFactory.get_statistics(self.population)
        self.triggers = Triggers()
        self.updatecount = 1
        self.max_updates = Configuration.get_max_number_of_updates()
        self.viewers = []

    @staticmethod
    def set_config_file_name(filename: str) -> None:
        PHYSIS._config_file = filename
        Log.status(f"CONFIGURATION FILE: {filename}")

    @staticmethod
    def get_instance() -> "PHYSIS":
        if PHYSIS._instance is None:
            if PHYSIS._config_file == "":
                Log.error("Filename of the configfile isn't set. Unable to start the core system.")
                raise RuntimeError("Config file name is not set")
            PHYSIS._instance = PHYSIS(PHYSIS._config_file)
        return PHYSIS._instance

    def run(self) -> None:
        Log.print_memory_info()
        Log.status(f"PHYSIS system is ready to run {self.max_updates} updates.\\n")
        try:
            while self.updatecount < self.max_updates:
                self.population.update()
                self.triggers.process_actual_triggers(self.updatecount)
                self.statistics.gather_information(self.updatecount)
                for viewer in self.viewers:
                    viewer.refresh()
                self.updatecount += 1
        except Exception as exc:
            Log.print_memory_info()
            Log.error(exc)
        Log.status("THE END")

    def get_population(self):
        return self.population

    def get_update_count(self) -> int:
        return self.updatecount

    def set_viewers(self, viewers) -> None:
        self.viewers = list(viewers)
