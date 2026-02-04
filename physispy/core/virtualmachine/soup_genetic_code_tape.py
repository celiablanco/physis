from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.genotype.genome import Genome
from physispy.core.virtualmachine.instruction_set import InstructionSet
from physispy.log import Log
from physispy.core.virtualmachine.genetic_code_tape import GeneticCodeTape


class SoupGeneticCodeTape(GeneticCodeTape):

    pool = []
    attributes = []

    def __init__(self, filename_or_loc, size: int | None = None):
        self.instruction_set = InstructionSet.get_instance()
        self.blank_inst = self.instruction_set.get_blank_instruction().inst_code
        self.loc = 0
        self.size = 0
        self.allocated_size = 0
        self.alreadyallocated = False
        self.child_loc = 0
        self.child_size = 0

        if isinstance(filename_or_loc, str):
            self._load_from_file(filename_or_loc)
        else:
            self.loc = int(filename_or_loc)
            self.size = int(size)

    def _load_from_file(self, filename: str) -> None:
        try:
            self.loc = self._env().get_randomness().next_int(len(self.pool))
            with open(filename, "r") as f:
                lines = f.read().splitlines()
            v = []
            for buffer in lines:
                if buffer.startswith("#") or buffer.strip() == "":
                    continue
                try:
                    v.append(int(buffer))
                except ValueError:
                    instr = self.instruction_set.get_instruction_by_name(buffer.strip())
                    v.append(instr.inst_code)
            self.size = len(v)
            for i, inst in enumerate(v):
                self.write(i, inst)
        except Exception as exc:
            Log.error(f"while reading codes from {filename} {exc}")

    def read(self, position: int) -> int:
        pos = position + self.loc
        while pos < 0:
            pos += len(self.pool)
        pos = pos % len(self.pool)
        return self.pool[pos]

    def fetch_inst(self, position: int) -> int:
        pos = position + self.loc
        if pos < 0 or pos >= len(self.pool):
            return self.blank_inst
        self.attributes[pos] |= self.EXECUTED
        return self.pool[pos]

    def write(self, position: int, value: int) -> None:
        pos = position + self.loc
        while pos < 0:
            pos += len(self.pool)
        pos = pos % len(self.pool)
        self.pool[pos] = value

    def clear_executed_flag(self, position: int) -> None:
        pos = position + self.loc
        while pos < 0:
            pos += len(self.pool)
        pos = pos % len(self.pool)
        self.attributes[pos] = self.attributes[pos] & (~self.EXECUTED)

    def is_allocation_possible(self, numberof_newcells: int) -> bool:
        return (
            (not self.alreadyallocated)
            and ((Configuration.get_min_allocation_ratio() * self.size) < numberof_newcells)
            and ((Configuration.get_max_allocation_ratio() * self.size) > numberof_newcells)
        )

    def allocate(self, numberof_newcells: int) -> None:
        self.allocated_size = numberof_newcells
        self.alreadyallocated = True

    def is_allocated(self) -> bool:
        return self.alreadyallocated

    def is_proliferation_possible(self) -> bool:
        return self.alreadyallocated

    def divide(self):
        self.alreadyallocated = False
        child_tape = SoupGeneticCodeTape(self.child_loc, self.child_size)
        if self._env().divide_should_be_mutated():
            child_tape.mutate(self._env().get_randomness().next_int(child_tape.get_size()))
        if self._env().should_be_inserted():
            child_tape.insert()
        if self._env().should_be_deleted():
            child_tape.delete()
        return child_tape

    def mutate(self, position: int) -> None:
        pos = position + self.loc
        while pos < 0:
            pos += len(self.pool)
        pos = pos % len(self.pool)
        self.pool[pos] = self.instruction_set.get_instruction_code_randomly()
        self.attributes[pos] |= self.MUTATED

    def is_mutated(self, position: int) -> bool:
        pos = position + self.loc
        while pos < 0:
            pos += len(self.pool)
        pos = pos % len(self.pool)
        return (self.attributes[pos] & self.MUTATED) == self.MUTATED

    def is_copied(self, position: int) -> bool:
        pos = position + self.loc
        while pos < 0:
            pos += len(self.pool)
        pos = pos % len(self.pool)
        return (self.attributes[pos] & self.COPIED) == self.COPIED

    def is_executed(self, position: int) -> bool:
        pos = position + self.loc
        while pos < 0:
            pos += len(self.pool)
        pos = pos % len(self.pool)
        return (self.attributes[pos] & self.EXECUTED) == self.EXECUTED

    def copy(self, source: int, destination: int) -> bool:
        src = self.loc + source
        while src < 0:
            src = len(self.pool) + src
        src = src % len(self.pool)

        dest = self.loc + destination
        while dest < 0:
            dest = len(self.pool) + dest
        dest = dest % len(self.pool)
        if self._env().copy_should_be_mutated():
            self.pool[dest] = self.instruction_set.get_instruction_code_randomly()
            self.attributes[dest] |= self.MUTATED | self.COPIED
        else:
            self.pool[dest] = self.pool[source]
            self.attributes[dest] |= self.COPIED
        return True

    def block_copy(self, source: int, destination: int, length: int) -> bool:
        src = self.loc + source
        while src < 0:
            src = len(self.pool) + src
        src = src % len(self.pool)

        dest = self.loc + destination
        while dest < 0:
            dest = len(self.pool) + dest
        dest = dest % len(self.pool)

        if self.alreadyallocated:
            self.child_loc = dest
            self.child_size = length

        for _ in range(length):
            if self._env().copy_should_be_mutated():
                self.pool[dest] = self.instruction_set.get_instruction_code_randomly()
                self.attributes[dest] |= self.MUTATED | self.COPIED
            else:
                self.pool[dest] = self.pool[src]
                self.attributes[dest] |= self.COPIED
            dest = (dest + 1) % len(self.pool)
            src = (src + 1) % len(self.pool)
        return True

    def insert(self) -> None:
        # not implemented in Java
        return

    def delete(self) -> None:
        # not implemented in Java
        return

    def get_size(self) -> int:
        return self.size

    def contains(self, instcode: int) -> bool:
        for i in range(self.size):
            if self.pool[(self.loc + i) % len(self.pool)] == instcode:
                return True
        return False

    def calculate_effective_length(self) -> int:
        num = 0
        pos = self.loc
        for _ in range(self.size):
            pos = (pos + 1) % len(self.pool)
            if (self.attributes[pos] & self.EXECUTED) != 0:
                num += 1
        return num

    def get_genome(self):
        genes = [self.read(i) for i in range(self.size)]
        return Genome(genes)

    def get_child_genome(self):
        genes = [self.get_child_instruction(i) for i in range(self.child_size)]
        return Genome(genes)

    def get_child_instruction(self, position: int) -> int:
        pos = position + self.loc
        pos = pos % len(self.pool)
        return self.pool[pos]

    @staticmethod
    def _env():
        from physispy.core.physis import PHYSIS

        return PHYSIS.environment
