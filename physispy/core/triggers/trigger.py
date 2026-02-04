from __future__ import annotations


class Trigger:
    def should_be_executed(self, update_count: int) -> bool:
        raise NotImplementedError

    def should_be_removed(self) -> bool:
        raise NotImplementedError

    def execute(self) -> None:
        raise NotImplementedError

    def initialize(self, parameters) -> None:
        raise NotImplementedError

    def set_parameters(self, parameters) -> None:
        raise NotImplementedError
