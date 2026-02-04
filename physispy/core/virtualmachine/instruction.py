from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Instruction:
    type_code: int
    inst_code: int
    mnemonic: str
    operands: int
