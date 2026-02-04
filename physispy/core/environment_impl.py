from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.environment import Environment
from physispy.core.event.events import InteractionEvent, ProliferationEvent
from physispy.core.nursing.nurse_factory import NurseFactory
from physispy.core.randomness_factory import RandomnessFactory
from physispy.core.task.task_library import TaskLibrary
from physispy.core.genotype.gene_bank import GeneBank
from physispy.log import Log


class EnvironmentImpl(Environment):
    TASK_FILE = "task_filename"
    COPY_MUTATION_RATE = "copy_mutation_rate"
    DIVIDE_MUTATION_RATE = "divide_mutation_rate"
    INSERT_RATE = "divide_insert_rate"
    DELETE_RATE = "divide_delete_rate"
    INPUT_DATA_HIGHER_BOUND = "input_data_higher_bound"

    def __init__(self) -> None:
        self.rnd = RandomnessFactory.create_randomness()
        self.tasklibrary = TaskLibrary()
        self.tasklibrary.build_library(
            Configuration.get_physis_home() + Configuration.get_property(self.TASK_FILE)
        )
        self.copy_mutation_rate = float(Configuration.get_property(self.COPY_MUTATION_RATE))
        self.divide_mutation_rate = float(Configuration.get_property(self.DIVIDE_MUTATION_RATE))
        self.insert_rate = float(Configuration.get_property(self.INSERT_RATE))
        self.delete_rate = float(Configuration.get_property(self.DELETE_RATE))
        self.input_data_higher_bound = int(
            Configuration.get_property(self.INPUT_DATA_HIGHER_BOUND)
        )
        self.nurse = NurseFactory.get_nurse()
        self.lifespace = None

    def get_task_library(self):
        return self.tasklibrary

    def set_life_space(self, lifespace):
        self.lifespace = lifespace

    def get_life_space(self):
        return self.lifespace

    def interaction_occured(self, interaction_event: InteractionEvent) -> None:
        try:
            actor = interaction_event.organism
            actor.recalculate_bonus(
                self.tasklibrary.check_io_activity(actor.get_metabolism(), actor.get_performed_tasks())
            )
        except Exception as exc:
            Log.error(exc)

    def proliferation_performed(self, prolevent: ProliferationEvent) -> None:
        try:
            parent = prolevent.organism
            if Configuration.is_gene_bank_enabled():
                GeneBank.register(parent.get_genome(), prolevent.new_seed.get_genome())

            parent.recalculate_effective_length()
            parent.recalculate_fitness()
            parent.set_fertile(True)

            self.nurse.place_new_born(prolevent.new_seed, self.lifespace.get_neighbours(parent), parent.get_merit())
            parent.get_vm().restart()
        except Exception as exc:
            Log.error(exc)

    def get_input_data(self) -> int:
        return self.rnd.next_int(self.input_data_higher_bound)

    def rotate_forward(self, digorg) -> None:
        try:
            current = digorg.get_neighbour()
            neighbours = self.lifespace.get_neighbours(digorg)
            while neighbours.has_next() and current != neighbours.next():
                pass
            if neighbours.has_next():
                digorg.set_neighbour(neighbours.next())
            else:
                neighbours.reset()
                digorg.set_neighbour(neighbours.next())
        except Exception as exc:
            Log.error(exc)

    def copy_should_be_mutated(self) -> bool:
        return self.rnd.next_double() < self.copy_mutation_rate

    def divide_should_be_mutated(self) -> bool:
        return self.rnd.next_double() < self.divide_mutation_rate

    def should_be_inserted(self) -> bool:
        return self.rnd.next_double() < self.insert_rate

    def should_be_deleted(self) -> bool:
        return self.rnd.next_double() < self.delete_rate

    def get_neighbour_randomly(self, digorg):
        return self.lifespace.get_neighbours(digorg).randomly()

    def get_randomness(self):
        return self.rnd
