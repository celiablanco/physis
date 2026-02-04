from __future__ import annotations

from physispy.core.virtualmachine.physis_virtual_machine import PhysisVirtualMachine
from physispy.core.virtualmachine.instruction_set import InstructionSet
from physispy.core.event.events import ProliferationEvent, InteractionEvent
from physispy.log import Log


class MarVM(PhysisVirtualMachine):
    STACK_SIZE = 16
    EMPTY = 0
    FULL = STACK_SIZE

    label_f = 10
    label_b = 11
    if_less = 20
    if_n_equ = 21
    jump_f = 22
    jump_b = 23
    shift_r = 30
    shift_l = 31
    inc = 32
    dec = 33
    add = 40
    sub = 41
    nand = 42
    swap = 43
    copy = 50
    allocate = 51
    divide = 52
    get = 60
    put = 61
    count_f = 62
    count_b = 63
    top2reg = 70
    push = 71
    pop = 72
    zero = 73
    rotate_f = 80
    rotate_b = 81
    rotate_rand = 82
    nop = 90

    prolevnt = ProliferationEvent(None, None)
    interactevnt = InteractionEvent(None)

    def __init__(self) -> None:
        super().__init__()
        self.stack = [0] * self.STACK_SIZE
        self.SP = self.EMPTY
        self.register = 0
        self.IP = 0

    def execute(self, number_of_instructions: int | None = None) -> None:
        if number_of_instructions is None:
            self._execute_one()
        else:
            for _ in range(number_of_instructions):
                self._execute_one()

    def _execute_one(self) -> None:
        try:
            inst = self.tape.read(self.IP)
            if inst == self.label_f:
                self.increment_ip(1)
            elif inst == self.label_b:
                self.increment_ip(1)
            elif inst == self.blank:
                self.tape.clear_executed_flag(self.IP)
                self.increment_ip(1)
            elif inst == self.nop:
                self.tape.clear_executed_flag(self.IP)
                self.increment_ip(1)
            elif inst == self.if_less:
                self.ifless()
            elif inst == self.if_n_equ:
                self.if_n_equ_fn()
            elif inst == self.jump_f:
                self.jump_f_fn()
            elif inst == self.jump_b:
                self.jump_b_fn()
            elif inst == self.shift_r:
                self.shift_r_fn()
            elif inst == self.shift_l:
                self.shift_l_fn()
            elif inst == self.inc:
                self.inc_fn()
            elif inst == self.dec:
                self.dec_fn()
            elif inst == self.add:
                self.add_fn()
            elif inst == self.sub:
                self.sub_fn()
            elif inst == self.nand:
                self.nand_fn()
            elif inst == self.swap:
                self.swap_fn()
            elif inst == self.copy:
                self.copy_fn()
            elif inst == self.allocate:
                self.allocate_fn()
            elif inst == self.divide:
                self.divide_fn()
            elif inst == self.get:
                self.get_fn()
            elif inst == self.put:
                self.put_fn()
            elif inst == self.count_f:
                self.count_f_fn()
            elif inst == self.count_b:
                self.count_b_fn()
            elif inst == self.top2reg:
                self.top2reg_fn()
            elif inst == self.push:
                self.push_fn()
            elif inst == self.pop:
                self.pop_fn()
            elif inst == self.zero:
                self.zero_fn()
            elif inst == self.rotate_f:
                self.rotate_f_fn()
            elif inst == self.rotate_b:
                self.rotate_b_fn()
            elif inst == self.rotate_rand:
                self.rotate_rand_fn()
            self.counter += 1
        except Exception as exc:
            Log.error(f"Error in MarVM's main cycle: SP = {self.SP} {exc}")
            raise

    def reset(self) -> None:
        self.restart()
        self.gestation_time = self.GESTATION_TIME_INVALID

    def restart(self) -> None:
        self.register = 0
        self.stack_clear()
        self.set_ip(0)
        self.counter = 0

    def get_genome(self):
        return self.tape.get_genome()

    def get_state(self) -> str:
        sb = [f"IP: {self.IP} REGISTER: {self.register} STACK: ["]
        for i in range(self.SP):
            sb.append(f" {self.stack[i]} ")
        sb.append("]")
        sb.append(
            f"\n\nINST: {InstructionSet.get_instance().get_instruction_mnemonic(self.tape.read(self.IP))}"
        )
        return "".join(sb)

    def get_processor_information(self) -> str:
        return ""

    def increment_ip(self, value: int) -> None:
        self.IP = (self.IP + value) % self.tape.get_size()

    def set_ip(self, value: int) -> None:
        self.IP = value

    def ifless(self) -> None:
        if (not self.stack_empty()) and (self.stack_top() < self.register):
            self.increment_ip(1)
        else:
            self.increment_ip(2)

    def if_n_equ_fn(self) -> None:
        if (not self.stack_empty()) and (self.stack_top() != self.register):
            self.increment_ip(1)
        else:
            self.increment_ip(2)

    def jump_f_fn(self) -> None:
        if not self.tape.contains(self.label_f):
            self.tape.clear_executed_flag(self.IP)
            self.increment_ip(1)
            return

        tape_size = self.tape.get_size()
        i = (self.IP + 1) % tape_size
        numberof_jumps = 1
        while self.tape.fetch_inst(i) in (self.jump_f, self.jump_b):
            numberof_jumps += 1
            i = (i + 1) % tape_size

        for _ in range(numberof_jumps):
            while self.tape.fetch_inst(i) != self.label_f:
                i = (i + 1) % tape_size
        self.set_ip(i)

    def jump_b_fn(self) -> None:
        if not self.tape.contains(self.label_b):
            self.tape.clear_executed_flag(self.IP)
            self.increment_ip(1)
            return

        tape_size = self.tape.get_size()
        i = (self.IP + 1) % tape_size
        numberof_jumps = 1
        while self.tape.fetch_inst(i) in (self.jump_f, self.jump_b):
            numberof_jumps += 1
            i = (i + 1) % tape_size

        i = self.IP
        for _ in range(numberof_jumps):
            while self.tape.fetch_inst(i) != self.label_b:
                i -= 1
                if i < 0:
                    i = tape_size - 1
        self.set_ip(i)

    def shift_r_fn(self) -> None:
        if not self.stack_empty():
            self.stack_push(self.stack_pop() >> 1)
        else:
            self.tape.clear_executed_flag(self.IP)
        self.increment_ip(1)

    def shift_l_fn(self) -> None:
        if not self.stack_empty():
            self.stack_push(self.stack_pop() << 1)
        else:
            self.tape.clear_executed_flag(self.IP)
        self.increment_ip(1)

    def inc_fn(self) -> None:
        if not self.stack_empty():
            self.stack_push(self.stack_pop() + 1)
        else:
            self.tape.clear_executed_flag(self.IP)
        self.increment_ip(1)

    def dec_fn(self) -> None:
        if not self.stack_empty():
            self.stack_push(self.stack_pop() - 1)
        else:
            self.tape.clear_executed_flag(self.IP)
        self.increment_ip(1)

    def add_fn(self) -> None:
        if self.SP >= 2:
            self.stack_push(self.stack_pop() + self.stack_pop())
        else:
            self.tape.clear_executed_flag(self.IP)
        self.increment_ip(1)

    def sub_fn(self) -> None:
        if self.SP >= 2:
            self.stack_push((-self.stack_pop()) + self.stack_pop())
        else:
            self.tape.clear_executed_flag(self.IP)
        self.increment_ip(1)

    def nand_fn(self) -> None:
        if self.SP >= 2:
            self.stack_push(~(self.stack_pop() & self.stack_pop()))
        else:
            self.tape.clear_executed_flag(self.IP)
        self.increment_ip(1)

    def swap_fn(self) -> None:
        if self.SP >= 2:
            tmp1 = self.stack_pop()
            tmp2 = self.stack_pop()
            self.stack_push(tmp1)
            self.stack_push(tmp2)
        else:
            self.tape.clear_executed_flag(self.IP)
        self.increment_ip(1)

    def copy_fn(self) -> None:
        if self.stack_empty():
            self.tape.clear_executed_flag(self.IP)
            self.increment_ip(1)
            return
        if not self.tape.copy(self.stack_top(), self.stack_top() + self.register):
            self.tape.clear_executed_flag(self.IP)
        self.increment_ip(1)

    def allocate_fn(self) -> None:
        if self.tape.is_allocation_possible(self.register):
            self.tape.allocate(self.register)
        else:
            self.tape.clear_executed_flag(self.IP)
        self.increment_ip(1)

    def divide_fn(self) -> None:
        try:
            if not self.tape.is_proliferation_possible():
                self.tape.clear_executed_flag(self.IP)
                self.increment_ip(1)
                return
            self.gestation_time = self.counter
            self.prolevnt.refill(self.tape.divide(), self.bearer)
            self._env().proliferation_performed(self.prolevnt)
        except Exception as exc:
            Log.error(exc)

    def put_fn(self) -> None:
        try:
            if self.stack_empty():
                self.tape.clear_executed_flag(self.IP)
                self.increment_ip(1)
                return
            if not self.bearer.get_metabolism().is_output_full():
                self.bearer.get_metabolism().put_output_value(self.stack_pop())
                self.interactevnt.refill(self.bearer)
                self._env().interaction_occured(self.interactevnt)
            else:
                self.bearer.get_metabolism().clear()
        except Exception as exc:
            Log.error(exc)
        self.increment_ip(1)

    def get_fn(self) -> None:
        try:
            if not self.bearer.get_metabolism().is_input_full() and (not self.stack_full()):
                self.stack_push(self._env().get_input_data())
                self.bearer.get_metabolism().put_input_value(self.stack_top())
                self.interactevnt.refill(self.bearer)
                self._env().interaction_occured(self.interactevnt)
            else:
                self.tape.clear_executed_flag(self.IP)
            self.increment_ip(1)
        except Exception as exc:
            Log.error(exc)

    def count_f_fn(self) -> None:
        if not self.tape.contains(self.label_f):
            self.tape.clear_executed_flag(self.IP)
            self.increment_ip(1)
            return
        tape_size = self.tape.get_size()
        i = 1
        numberof_counts = 1
        while self.tape.fetch_inst((self.IP + i) % tape_size) in (self.count_f, self.count_b):
            numberof_counts += 1
            i += 1
        k = (self.IP + i) % tape_size
        for _ in range(numberof_counts):
            while self.tape.fetch_inst(k) != self.label_f:
                k = (k + 1) % tape_size
                i += 1
        self.register = i + 1
        self.increment_ip(1)

    def count_b_fn(self) -> None:
        if not self.tape.contains(self.label_b):
            self.tape.clear_executed_flag(self.IP)
            self.increment_ip(1)
            return
        tape_size = self.tape.get_size()
        numberof_counts = 1
        while self.tape.fetch_inst((self.IP + numberof_counts) % tape_size) in (
            self.count_f,
            self.count_b,
        ):
            numberof_counts += 1

        i = 0
        k = self.IP
        for _ in range(numberof_counts):
            while self.tape.fetch_inst(k) != self.label_b:
                k -= 1
                if k < 0:
                    k = tape_size - 1
                i += 1
        self.register = i
        self.increment_ip(1)

    def top2reg_fn(self) -> None:
        if not self.stack_empty():
            self.register = self.stack_top()
        else:
            self.tape.clear_executed_flag(self.IP)
        self.increment_ip(1)

    def push_fn(self) -> None:
        if not self.stack_full():
            self.stack_push(self.register)
        self.increment_ip(1)

    def pop_fn(self) -> None:
        if not self.stack_empty():
            self.register = self.stack_pop()
        else:
            self.tape.clear_executed_flag(self.IP)
        self.increment_ip(1)

    def rotate_f_fn(self) -> None:
        self._env().rotate_forward(self.bearer)
        self.increment_ip(1)

    def rotate_b_fn(self) -> None:
        self.increment_ip(1)

    def rotate_rand_fn(self) -> None:
        self.increment_ip(1)

    def zero_fn(self) -> None:
        if not self.stack_full():
            self.stack_push(0)
        self.increment_ip(1)

    def stack_push(self, val: int) -> None:
        self.stack[self.SP] = val
        self.SP += 1

    def stack_pop(self) -> int:
        self.SP -= 1
        return self.stack[self.SP]

    def stack_top(self) -> int:
        return self.stack[self.SP - 1]

    def stack_empty(self) -> bool:
        return self.SP == self.EMPTY

    def stack_full(self) -> bool:
        return self.SP == self.FULL

    def stack_clear(self) -> None:
        self.SP = self.EMPTY

    @staticmethod
    def _env():
        from physispy.core.physis import PHYSIS

        return PHYSIS.environment
