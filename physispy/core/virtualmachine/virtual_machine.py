from __future__ import annotations

from abc import ABC, abstractmethod


class VirtualMachine(ABC):
    @abstractmethod
    def execute(self, number_of_instructions: int | None = None) -> None:
        raise NotImplementedError

    @abstractmethod
    def reset(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_state(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_processor_information(self) -> str:
        raise NotImplementedError
