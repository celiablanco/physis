from __future__ import annotations

from abc import ABC, abstractmethod


class Task(ABC):
    @abstractmethod
    def get_input_size(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def get_output_size(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def check_activity(self, input_vals, output_vals) -> bool:
        raise NotImplementedError

    @abstractmethod
    def get_merit_multiplier(self, nth: int) -> float:
        raise NotImplementedError

    @abstractmethod
    def set_merit_multipliers(self, meritmultipliers) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_number_of_rewarded_performs(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def change_bonuses(self, multiplier: float) -> None:
        raise NotImplementedError

    @abstractmethod
    def should_be_cleared(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def increase_counter(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_counter(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def get_name(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_id(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def set_id(self, task_id: int) -> None:
        raise NotImplementedError
