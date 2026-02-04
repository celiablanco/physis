from __future__ import annotations

from abc import ABC, abstractmethod

from physispy.core.virtualmachine.code_tape import CodeTape


class GeneticCodeTape(CodeTape, ABC):
    EXECUTED = 1
    COPIED = 2
    MUTATED = 4
    EXECUTED_OR_COPIED = EXECUTED | COPIED

    @abstractmethod
    def fetch_inst(self, position: int) -> int:
        raise NotImplementedError

    @abstractmethod
    def is_allocation_possible(self, number_of_newcells: int) -> bool:
        raise NotImplementedError

    @abstractmethod
    def allocate(self, number_of_newcells: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def is_allocated(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def is_proliferation_possible(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def divide(self) -> "GeneticCodeTape":
        raise NotImplementedError

    @abstractmethod
    def contains(self, instcode: int) -> bool:
        raise NotImplementedError

    @abstractmethod
    def is_mutated(self, position: int) -> bool:
        raise NotImplementedError

    @abstractmethod
    def is_copied(self, position: int) -> bool:
        raise NotImplementedError

    @abstractmethod
    def is_executed(self, position: int) -> bool:
        raise NotImplementedError

    @abstractmethod
    def clear_executed_flag(self, position: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def mutate(self, position: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def insert(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def delete(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def copy(self, source: int, destination: int) -> bool:
        raise NotImplementedError

    @abstractmethod
    def block_copy(self, source: int, destination: int, length: int) -> bool:
        raise NotImplementedError

    @abstractmethod
    def calculate_effective_length(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def get_genome(self):
        raise NotImplementedError

    @abstractmethod
    def get_child_genome(self):
        raise NotImplementedError
