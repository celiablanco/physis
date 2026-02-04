from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional

from physispy.core.config import Configuration
from physispy.core.randomness import Randomness
from physispy.log import Log
from physispy.core.virtualmachine.instruction import Instruction


class InstructionSet:
    _instance: Optional["InstructionSet"] = None

    BLANK_INSTRUCTION = Instruction(0, -1, "blank", 0)

    def __init__(self, instruction_file_name: str, rng: Optional[Randomness] = None) -> None:
        Log.status(f"Reading instructionset from file: {instruction_file_name}")
        self.type_names: Dict[int, str] = {}
        self.instructions_by_codes: Dict[int, Instruction] = {}
        self.instructions_by_names: Dict[str, Instruction] = {}
        self.name = ""
        self.size = 0
        self.instcode_array: List[Instruction] = []
        self.random = rng
        self._load(instruction_file_name)

    @classmethod
    def get_instance(cls, instructionset_file: Optional[str] = None, rng: Optional[Randomness] = None) -> "InstructionSet":
        if cls._instance is None:
            if instructionset_file is None:
                instructionset_file = Configuration.get_physis_home() + Configuration.get_property("instructionset")
            cls._instance = InstructionSet(instructionset_file, rng)
        elif rng is not None and cls._instance.random is None:
            cls._instance.random = rng
        return cls._instance

    def _load(self, instruction_file_name: str) -> None:
        path = Path(instruction_file_name)
        lines = path.read_text().splitlines()
        if not lines:
            raise ValueError(f"Empty instruction set file: {instruction_file_name}")
        self.name = lines[0].strip()

        self.instructions_by_names[self.BLANK_INSTRUCTION.mnemonic] = self.BLANK_INSTRUCTION
        self.instructions_by_codes[self.BLANK_INSTRUCTION.inst_code] = self.BLANK_INSTRUCTION

        actual_type_code: Optional[int] = None

        for raw in lines[1:]:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            tokens = line.split()
            if tokens[0] == "TYPE":
                if len(tokens) < 3:
                    continue
                type_name = tokens[1]
                actual_type_code = int(tokens[2])
                self.type_names[actual_type_code] = type_name
                continue

            if actual_type_code is None:
                continue
            instruction_name = tokens[0]
            instruction_code = int(tokens[1])
            number_of_operands = int(tokens[2])
            instruction = Instruction(actual_type_code, instruction_code, instruction_name, number_of_operands)
            self.instructions_by_names[instruction_name] = instruction
            self.instructions_by_codes[instruction_code] = instruction
            self.size += 1

        self.instcode_array = list(self.instructions_by_codes.values())
        Log.status(
            f"{Log.get_timestamp()} InstructionSet: {self.name} with {self.size} instructions is successfully created."
        )

    def get_type_name(self, instruction_type_code: int) -> Optional[str]:
        return self.type_names.get(instruction_type_code)

    def get_instruction(self, instruction_code: int) -> Optional[Instruction]:
        return self.instructions_by_codes.get(instruction_code)

    def get_instruction_by_name(self, instname: str) -> Optional[Instruction]:
        return self.instructions_by_names.get(instname)

    def get_instruction_by_code(self, code: int) -> Optional[Instruction]:
        return self.instructions_by_codes.get(code)

    def get_instruction_mnemonic(self, instruction_code: int) -> str:
        instr = self.instructions_by_codes.get(instruction_code)
        if instr is not None:
            return instr.mnemonic
        return str(instruction_code)

    def get_blank_instruction(self) -> Instruction:
        return self.BLANK_INSTRUCTION

    def get_instruction_code_randomly(self) -> int:
        if self.random is None:
            raise RuntimeError("InstructionSet random generator not set")
        return self.instcode_array[self.random.next_int(len(self.instcode_array))].inst_code

    def get_name(self) -> str:
        return self.name

    def get_size(self) -> int:
        return self.size
