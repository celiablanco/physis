from __future__ import annotations

from physispy.core.event.events import InteractionEventListener, ProliferationEventListener


class Environment(InteractionEventListener, ProliferationEventListener):
    def get_task_library(self):
        raise NotImplementedError

    def set_life_space(self, lifespace):
        raise NotImplementedError

    def get_life_space(self):
        raise NotImplementedError

    def get_input_data(self) -> int:
        raise NotImplementedError

    def rotate_forward(self, digorg) -> None:
        raise NotImplementedError

    def copy_should_be_mutated(self) -> bool:
        raise NotImplementedError

    def divide_should_be_mutated(self) -> bool:
        raise NotImplementedError

    def should_be_inserted(self) -> bool:
        raise NotImplementedError

    def should_be_deleted(self) -> bool:
        raise NotImplementedError

    def get_neighbour_randomly(self, digorg):
        raise NotImplementedError

    def get_randomness(self):
        raise NotImplementedError
