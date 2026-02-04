from __future__ import annotations

from physispy.core.virtualmachine.instruction_set import InstructionSet


class Genome:
    primes = [3, 5, 7, 11, 13, 17, 19, 23, 27, 29, 31, 37, 41, 47, 49, 51, 53, 57, 59, 61]

    def __init__(self, genes):
        self.genome = list(genes)

    def __str__(self) -> str:
        if self.genome is None:
            return "It's not a real codetape."
        inst_set = InstructionSet.get_instance()
        sb = []
        i = 0
        while i < len(self.genome):
            instr = inst_set.get_instruction_by_code(self.genome[i])
            if instr is not None:
                sb.append(instr.mnemonic)
                i += 1
                j = 0
                while j < instr.operands and i < len(self.genome):
                    sb.append(str(self.genome[i]))
                    j += 1
                    i += 1
            else:
                sb.append(str(self.genome[i]))
                i += 1
        sb.append("")
        return "\n".join(sb)

    def __eq__(self, other) -> bool:
        if not isinstance(other, Genome):
            return False
        return self.genome == other.genome

    def size(self) -> int:
        return len(self.genome)

    def __hash__(self) -> int:
        code = 0
        for i, val in enumerate(self.genome):
            code += val * self.primes[i % len(self.primes)]
        return code
