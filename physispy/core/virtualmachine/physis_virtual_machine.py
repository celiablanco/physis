from __future__ import annotations

from physispy.core.virtualmachine.virtual_machine import VirtualMachine


class PhysisVirtualMachine(VirtualMachine):
    blank = -1
    GESTATION_TIME_INVALID = 2**31 - 1

    def __init__(self) -> None:
        self.tape = None
        self.alien = None
        self.bearer = None
        self.gestation_time = self.GESTATION_TIME_INVALID
        self.counter = 0

    def get_gestation_time(self) -> int:
        return self.gestation_time

    def get_genome(self):
        raise NotImplementedError

    def get_effective_length(self) -> int:
        return self.tape.calculate_effective_length()

    def restart(self) -> None:
        raise NotImplementedError

    def load_code_tape(self, ct) -> None:
        self.tape = ct

    def set_bearer(self, bearer) -> None:
        self.bearer = bearer

    def get_bearer(self):
        return self.bearer
