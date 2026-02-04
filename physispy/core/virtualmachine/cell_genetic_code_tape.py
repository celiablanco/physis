from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.genotype.genome import Genome
from physispy.core.virtualmachine.instruction_set import InstructionSet
from physispy.log import Log
from physispy.core.virtualmachine.genetic_code_tape import GeneticCodeTape


class CellGeneticCodeTape(GeneticCodeTape):

    def __init__(self, filename_or_code, attribs=None):
        self.instruction_set = InstructionSet.get_instance()
        self.blank_inst = self.instruction_set.get_blank_instruction().inst_code
        self.memory = []
        self.child = None
        self.alreadyallocated = False
        self.attributes = []
        self.childattributes = None

        if isinstance(filename_or_code, str):
            self._load_from_file(filename_or_code)
        else:
            self.memory = list(filename_or_code)
            self.attributes = list(attribs)

    def _load_from_file(self, filename: str) -> None:
        try:
            with open(filename, "r") as f:
                lines = f.read().splitlines()
            v = []
            for buffer in lines:
                if buffer.startswith("#") or buffer.strip() == "":
                    continue
                try:
                    if "#" in buffer:
                        v.append(int(buffer[: buffer.index("#") - 1]))
                    else:
                        v.append(int(buffer))
                except ValueError:
                    name = buffer.strip()
                    if "#" in buffer:
                        name = buffer[: buffer.index("#") - 1].strip()
                    instr = self.instruction_set.get_instruction_by_name(name)
                    v.append(instr.inst_code)
            self.memory = v
            self.attributes = [0] * len(self.memory)
        except Exception as exc:
            Log.error(f"while reading codes from {filename} {exc}")

    def read(self, position: int) -> int:
        full_length = len(self.memory) + (len(self.child) if self.child is not None else 0)
        if full_length == 0:
            return self.blank_inst
        position = abs(position % full_length)
        if position < len(self.memory):
            return self.memory[position]
        return self.child[position - len(self.memory)]

    def write(self, position: int, value: int) -> None:
        full_length = len(self.memory) + (len(self.child) if self.child is not None else 0)
        if full_length == 0:
            return
        position = abs(position % full_length)
        if position < len(self.memory):
            self.memory[position] = value
        else:
            idx = position - len(self.memory)
            self.child[idx] = value
            self.childattributes[idx] |= self.COPIED
            if self._env().copy_should_be_mutated():
                self.child[idx] = self.instruction_set.get_instruction_code_randomly()
                self.childattributes[idx] |= self.MUTATED

    def fetch_inst(self, position: int) -> int:
        if position < 0 or position >= len(self.memory):
            return self.blank_inst
        self.attributes[position] |= self.EXECUTED
        return self.memory[position]

    def is_allocation_possible(self, number_of_newcells: int) -> bool:
        return (
            (not self.alreadyallocated)
            and ((Configuration.get_min_allocation_ratio() * len(self.memory)) < number_of_newcells)
            and ((Configuration.get_max_allocation_ratio() * len(self.memory)) > number_of_newcells)
        )

    def allocate(self, numberof_newcells: int) -> None:
        if not self.alreadyallocated:
            self.child = [self.blank_inst] * numberof_newcells
            self.childattributes = [0] * numberof_newcells
            self.alreadyallocated = True

    def is_allocated(self) -> bool:
        return self.alreadyallocated

    def is_proliferation_possible(self) -> bool:
        return self.alreadyallocated and (
            Configuration.get_min_proliferation_ratio() * len(self.memory)
            < self._get_number_of_copied_in_child()
        )

    def divide(self) -> "GeneticCodeTape":
        child_tape = CellGeneticCodeTape(self.child, self.childattributes)
        if self._env().divide_should_be_mutated():
            child_tape.mutate(self._env().get_randomness().next_int(child_tape.get_size()))
        if self._env().should_be_inserted():
            child_tape.insert()
        if self._env().should_be_deleted():
            child_tape.delete()
        self.child = None
        self.childattributes = None
        self.alreadyallocated = False
        return child_tape

    def contains(self, instcode: int) -> bool:
        return instcode in self.memory

    def is_mutated(self, position: int) -> bool:
        return (self.attributes[position] & self.MUTATED) == self.MUTATED

    def is_copied(self, position: int) -> bool:
        return (self.attributes[position] & self.COPIED) == self.COPIED

    def is_executed(self, position: int) -> bool:
        return (self.attributes[position] & self.EXECUTED) == self.EXECUTED

    def clear_executed_flag(self, position: int) -> None:
        self.attributes[position] = self.attributes[position] & (~self.EXECUTED)

    def mutate(self, position: int) -> None:
        self.memory[position] = self.instruction_set.get_instruction_code_randomly()
        self.attributes[position] |= self.MUTATED

    def insert(self) -> None:
        newmemory = [0] * (len(self.memory) + 1)
        newattributes = [0] * (len(self.attributes) + 1)
        pos = self._env().get_randomness().next_int(len(newmemory))
        if pos == 0:
            newmemory[0] = self.instruction_set.get_instruction_code_randomly()
            newattributes[0] = self.MUTATED
            newmemory[1:] = self.memory
            newattributes[1:] = self.attributes
        elif pos == len(newmemory) - 1:
            newmemory[pos] = self.instruction_set.get_instruction_code_randomly()
            newattributes[pos] = self.MUTATED
            newmemory[: len(self.memory)] = self.memory
            newattributes[: len(self.attributes)] = self.attributes
        else:
            newmemory[:pos] = self.memory[:pos]
            newattributes[:pos] = self.attributes[:pos]
            newmemory[pos] = self.instruction_set.get_instruction_code_randomly()
            newattributes[pos] = self.MUTATED
            newmemory[pos + 1 :] = self.memory[pos:]
            newattributes[pos + 1 :] = self.attributes[pos:]
        self.memory = newmemory
        self.attributes = newattributes

    def delete(self) -> None:
        newmemory = [0] * (len(self.memory) - 1)
        newattributes = [0] * (len(self.attributes) - 1)
        pos = self._env().get_randomness().next_int(len(newmemory))
        if pos == 0:
            newmemory[0] = self.instruction_set.get_instruction_code_randomly()
            newattributes[0] = self.MUTATED
            newmemory[1:] = self.memory[1:]
            newattributes[1:] = self.attributes[1:]
        elif pos == len(newmemory) - 1:
            newmemory[: len(newmemory)] = self.memory[: len(newmemory)]
            newattributes[: len(newattributes)] = self.attributes[: len(newattributes)]
        else:
            newmemory[:pos] = self.memory[:pos]
            newattributes[:pos] = self.attributes[:pos]
            newmemory[pos:] = self.memory[pos + 1 :]
            newattributes[pos:] = self.attributes[pos + 1 :]
        self.memory = newmemory
        self.attributes = newattributes

    def copy(self, source: int, destination: int) -> bool:
        if source < 0 or destination < 0:
            return False
        if self.child is not None:
            full_length = len(self.memory) + len(self.child)
            source = source % full_length
            destination = destination % full_length
            if destination < len(self.memory):
                if source < len(self.memory):
                    self.memory[destination] = self.memory[source]
                else:
                    self.memory[destination] = self.child[source - len(self.memory)]
                self.attributes[destination] |= self.COPIED
            else:
                dest_idx = destination - len(self.memory)
                if source < len(self.memory):
                    self.child[dest_idx] = self.memory[source]
                else:
                    self.child[dest_idx] = self.child[source - len(self.memory)]
                self.childattributes[dest_idx] |= self.COPIED
                if self._env().copy_should_be_mutated():
                    self.child[dest_idx] = self.instruction_set.get_instruction_code_randomly()
                    self.childattributes[dest_idx] |= self.MUTATED
        else:
            if destination < len(self.memory):
                if source < len(self.memory):
                    self.memory[destination] = self.memory[source]
                self.attributes[destination] |= self.COPIED
        return True

    def block_copy(self, source: int, destination: int, length: int) -> bool:
        raise RuntimeError("not implemented!!!")

    def calculate_effective_length(self) -> int:
        return sum(1 for a in self.attributes if (a & self.EXECUTED) != 0)

    def get_size(self) -> int:
        return len(self.memory)

    def get_genome(self):
        return Genome(list(self.memory))

    def get_child_genome(self):
        return Genome(list(self.child))

    @staticmethod
    def get_random_tape(length: int):
        instruction_set = InstructionSet.get_instance()
        tape = [instruction_set.get_instruction_code_randomly() for _ in range(length)]
        attribs = [0] * length
        return CellGeneticCodeTape(tape, attribs)

    def __str__(self) -> str:
        if self.memory is None:
            return "No real codetape."
        sb = []
        for code in self.memory:
            instr = self.instruction_set.get_instruction_by_code(code)
            if instr:
                sb.append(instr.mnemonic)
            else:
                sb.append(str(code))
        return "\n".join(sb)

    def _get_number_of_copied_in_child(self) -> int:
        num = 0
        for a in self.childattributes:
            if (a & self.COPIED) != 0:
                num += 1
        return num

    @staticmethod
    def _env():
        from physispy.core.physis import PHYSIS

        return PHYSIS.environment
