from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.scheduler.scheduler_factory import SchedulerFactory
from physispy.core.lifespace.lifespace_factory import LifeSpaceFactory
from physispy.core.virtualmachine.genetic_code_tape_factory import GeneticCodeTapeFactory
from physispy.log import Log


class Population:
    SEED_ORGANISM = "seed_organism"

    def __init__(self) -> None:
        self.scheduler = SchedulerFactory.get_scheduler()
        self.lifespace = LifeSpaceFactory.get_instance()

        seedorg_counter = 1
        while True:
            seedorg_name = Configuration.get_property(self.SEED_ORGANISM + str(seedorg_counter))
            if seedorg_name is not None:
                self.lifespace.inject_genome(
                    GeneticCodeTapeFactory.get_genetic_code_tape(
                        Configuration.get_physis_home() + seedorg_name
                    )
                )
                seedorg_counter += 1
            else:
                break

        from physispy.core.physis import PHYSIS

        PHYSIS.environment.set_life_space(self.lifespace)
        self.scheduler.fill_with_organisms(self.lifespace.get_all_organisms())

        self.max_age = 0
        self.max_age_ever_reached = 0
        self.average_age = 0.0
        self.max_merit = 0
        self.max_merit_ever_reached = 0
        self.min_merit = 0
        self.average_merit = 0.0
        self.max_fitness = 0.0
        self.max_fitness_ever_reached = 0.0
        self.min_fitness = 0.0
        self.average_fitness = 0.0
        self.max_genome_length = 0
        self.max_genome_length_ever_reached = 0
        self.average_genome_length = 0.0
        self.max_effective_length = 0
        self.max_effective_length_ever_reached = 0
        self.average_effective_length = 0.0
        self.number_of_living_organisms = 0
        self.number_of_fertile_organisms = 0

        self.max_fitness_org = None
        self.max_merit_org = None
        self.max_age_org = None
        self.max_glength_org = None
        self.max_elength_org = None

    def update(self) -> None:
        self.scheduler.schedule_update(Configuration.get_average_time_slice())
        self.update_state()

    def update_state(self) -> None:
        try:
            self.max_merit = 0
            self.min_merit = 2**31 - 1
            self.max_fitness = 0.0
            self.min_fitness = float("inf")
            self.max_age = 0
            self.max_genome_length = 0
            self.max_effective_length = 0
            self.average_effective_length = 0.0
            self.average_genome_length = 0.0
            self.average_fitness = 0.0
            self.average_age = 0.0
            self.average_merit = 0.0

            iterator = self.lifespace.get_all_organisms()

            living_orgs = 0
            fertile_orgs = 0
            merit_sum = 0
            fitness_sum = 0.0
            glength_sum = 0
            elength_sum = 0
            age_sum = 0

            while iterator.has_next():
                digorg = iterator.next()
                if digorg.is_alive():
                    age = digorg.get_age()
                    if age != 0:
                        digorg.recalculate_effective_length()
                    digorg.increase_age()
                    age += 1
                    living_orgs += 1

                    merit = digorg.get_merit()
                    if merit < self.min_merit:
                        self.min_merit = merit
                    if merit > self.max_merit:
                        self.max_merit = merit
                        self.max_merit_org = digorg
                    merit_sum += merit

                    if digorg.is_fertile():
                        fertile_orgs += 1
                        fitness = digorg.get_fitness()
                        genome_length = digorg.get_genome().size()
                        effective_length = digorg.get_effective_length()
                        age_sum += age
                        fitness_sum += fitness
                        glength_sum += genome_length
                        elength_sum += effective_length

                        if self.max_age < age:
                            self.max_age = age
                            self.max_age_org = digorg
                        if fitness < self.min_fitness:
                            self.min_fitness = fitness
                        if fitness > self.max_fitness:
                            self.max_fitness = fitness
                            self.max_fitness_org = digorg
                        if self.max_genome_length < genome_length:
                            self.max_genome_length = genome_length
                            self.max_glength_org = digorg
                        if self.max_effective_length < effective_length:
                            self.max_effective_length = effective_length
                            self.max_elength_org = digorg

            self.number_of_living_organisms = living_orgs
            self.number_of_fertile_organisms = fertile_orgs

            if self.max_age_ever_reached < self.max_age:
                self.max_age_ever_reached = self.max_age
            if self.max_fitness_ever_reached < self.max_fitness:
                self.max_fitness_ever_reached = self.max_fitness
            if self.max_merit_ever_reached < self.max_merit:
                self.max_merit_ever_reached = self.max_merit
            if self.max_effective_length_ever_reached < self.max_effective_length:
                self.max_effective_length_ever_reached = self.max_effective_length
            if self.max_genome_length_ever_reached < self.max_genome_length:
                self.max_genome_length_ever_reached = self.max_genome_length

            if self.number_of_living_organisms != 0:
                self.average_merit = merit_sum / self.number_of_living_organisms

            if self.number_of_fertile_organisms != 0:
                self.average_fitness = fitness_sum / fertile_orgs
                self.average_genome_length = glength_sum / fertile_orgs
                self.average_effective_length = elength_sum / fertile_orgs
                self.average_age = age_sum / fertile_orgs
        except Exception as exc:
            Log.error(exc)

    def get_all_organism(self):
        return self.lifespace.get_all_organisms()

    def get_population_size(self) -> int:
        return self.lifespace.get_size()

    def get_number_of_living_organisms(self) -> int:
        return self.number_of_living_organisms

    def get_number_of_fertile_organisms(self) -> int:
        return self.number_of_fertile_organisms

    def get_max_age(self) -> int:
        return self.max_age

    def get_max_age_ever_reached(self) -> int:
        return self.max_age_ever_reached

    def get_average_age(self) -> float:
        return self.average_age

    def get_max_merit(self) -> int:
        return self.max_merit

    def get_max_merit_ever_reached(self) -> int:
        return self.max_merit_ever_reached

    def get_min_merit(self) -> int:
        return self.min_merit

    def get_average_merit(self) -> float:
        return self.average_merit

    def get_max_fitness(self) -> float:
        return self.max_fitness

    def get_max_fitness_ever_reached(self) -> float:
        return self.max_fitness_ever_reached

    def get_min_fitness(self) -> float:
        return self.min_fitness

    def get_average_fitness(self) -> float:
        return self.average_fitness

    def get_max_genome_length(self) -> int:
        return self.max_genome_length

    def get_max_genome_length_ever_reached(self) -> int:
        return self.max_genome_length_ever_reached

    def get_average_genome_length(self) -> float:
        return self.average_genome_length

    def get_max_effective_length(self) -> int:
        return self.max_effective_length

    def get_max_effective_length_ever_reached(self) -> int:
        return self.max_effective_length_ever_reached

    def get_average_effective_length(self) -> float:
        return self.average_effective_length

    def get_max_fitness_organism(self):
        return self.max_fitness_org

    def get_max_merit_organism(self):
        return self.max_merit_org

    def get_max_genome_length_organism(self):
        return self.max_glength_org

    def get_max_effective_length_organism(self):
        return self.max_elength_org

    def get_max_age_organism(self):
        return self.max_age_org

    def __str__(self) -> str:
        return (
            f"AGE max: {self.max_age} maxer: {self.max_age_ever_reached} avg: {self.average_age}\n"
            f"FITNESS max:{self.max_fitness} maxer: {self.max_fitness_ever_reached} min: {self.min_fitness} avg: {self.average_fitness}\n"
            f"MERIT max: {self.max_merit} maxer: {self.max_merit_ever_reached} min: {self.min_merit} avg: {self.average_merit}\n"
            f"EFFECTIVE LENGTH max: {self.max_effective_length} maxer: {self.max_effective_length_ever_reached} avg: {self.average_effective_length}\n"
            f"GENOME LENGTH max: {self.max_genome_length} maxer: {self.max_genome_length_ever_reached} avg: {self.average_genome_length}\n"
        )
