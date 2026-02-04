from __future__ import annotations

from abc import ABC, abstractmethod


class CodeTape(ABC):
    @abstractmethod
    def read(self, position: int) -> int:
        raise NotImplementedError

    @abstractmethod
    def write(self, position: int, value: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_size(self) -> int:
        raise NotImplementedError
