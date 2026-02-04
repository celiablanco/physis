from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.merit import Merit
from physispy.core.metabolism import Metabolism
from physispy.core.task.performed_tasks_register import PerformedTasksRegister
from physispy.core.virtualmachine.virtual_machine_factory import VirtualMachineFactory


class DigitalOrganism:
    def vivify(self, neighbour, codetape, inherited_length: int) -> None:
        raise NotImplementedError

    def kill(self) -> None:
        raise NotImplementedError

    def increase_age(self) -> None:
        raise NotImplementedError

    def get_age(self) -> int:
        raise NotImplementedError

    def is_alive(self) -> bool:
        raise NotImplementedError

    def is_fertile(self) -> bool:
        raise NotImplementedError

    def set_fertile(self, fertility: bool) -> None:
        raise NotImplementedError

    def get_genome(self):
        raise NotImplementedError

    def get_metabolism(self):
        raise NotImplementedError

    def get_performed_tasks(self):
        raise NotImplementedError

    def update(self, cpu_cycles: int | None = None) -> None:
        raise NotImplementedError

    def get_vm(self):
        raise NotImplementedError

    def get_fitness(self) -> float:
        raise NotImplementedError

    def recalculate_fitness(self) -> None:
        raise NotImplementedError

    def recalculate_bonus(self, bonus_multiplier: float) -> None:
        raise NotImplementedError

    def get_bonus_multiplier(self) -> float:
        raise NotImplementedError

    def get_effective_length(self) -> int:
        raise NotImplementedError

    def recalculate_effective_length(self) -> None:
        raise NotImplementedError

    def get_merit(self) -> int:
        raise NotImplementedError

    def set_neighbour(self, digorg) -> None:
        raise NotImplementedError

    def get_neighbour(self):
        raise NotImplementedError

    def set_position_info(self, o) -> None:
        raise NotImplementedError

    def get_position_info(self):
        raise NotImplementedError


class DigitalOrganismImpl(DigitalOrganism):
    IT_DOESNT_COUNT_ANY_MORE = 2**31 - 1

    def __init__(self, vm_classname: str | None = None) -> None:
        self.age = 0
        self.isfertile = False
        self.is_alive_flag = False
        self.merit = Merit()
        self.metabolism = Metabolism(Configuration.get_max_task_size())
        self.performed_tasks = PerformedTasksRegister(Configuration.get_max_number_of_tasks())
        if vm_classname:
            self.vm = VirtualMachineFactory.get_physis_vm(vm_classname)
        else:
            self.vm = VirtualMachineFactory.get_physis_vm()
        self.vm.set_bearer(self)
        self.neighbour = None
        self.fitness = 0.0
        self.position_info = None

    def vivify(self, neighbour, codetape, inherited_length: int) -> None:
        self.performed_tasks.clear()
        self.is_alive_flag = True
        self.isfertile = False
        self.merit.set_effective_length(inherited_length)
        self.merit.set_bonus_multiplier(1)
        self.metabolism.clear()
        self.vm.load_code_tape(codetape)
        self.vm.reset()
        self.neighbour = neighbour
        self.age = 0

    def kill(self) -> None:
        self.is_alive_flag = False
        self.isfertile = False

    def increase_age(self) -> None:
        self.age += 1

    def get_age(self) -> int:
        return self.age

    def is_alive(self) -> bool:
        return self.is_alive_flag

    def is_fertile(self) -> bool:
        return self.isfertile

    def set_fertile(self, fertility: bool) -> None:
        self.isfertile = fertility

    def get_vm(self):
        return self.vm

    def get_genome(self):
        return self.vm.get_genome()

    def get_metabolism(self):
        return self.metabolism

    def get_performed_tasks(self):
        return self.performed_tasks

    def update(self, cpu_cycles: int | None = None) -> None:
        self.vm.execute(cpu_cycles)

    def get_fitness(self) -> float:
        return self.fitness

    def recalculate_fitness(self) -> None:
        self.fitness = self.get_merit() / float(self.vm.get_gestation_time())

    def recalculate_bonus(self, bonus_multiplier: float) -> None:
        self.merit.multiply_bonus(bonus_multiplier)

    def get_bonus_multiplier(self) -> float:
        return self.merit.get_bonus_multiplier()

    def get_effective_length(self) -> int:
        return self.merit.get_effective_length()

    def recalculate_effective_length(self) -> None:
        self.merit.set_effective_length(self.vm.get_effective_length())

    def get_merit(self) -> int:
        return self.merit.get_merit_value()

    def set_neighbour(self, digorg) -> None:
        self.neighbour = digorg

    def get_neighbour(self):
        return self.neighbour

    def set_position_info(self, o) -> None:
        self.position_info = o

    def get_position_info(self):
        return self.position_info

    def __str__(self) -> str:
        sb = []
        sb.append(f"#Age: {self.age}\n")
        sb.append(f"#Fitness: {self.get_fitness()}\n")
        sb.append(f"#Merit: {self.merit.get_merit_value()}\n")
        sb.append(f"#Effective length: {self.vm.get_effective_length()}\n")
        if self.vm.get_gestation_time() != self.vm.GESTATION_TIME_INVALID:
            sb.append(f"#Gestationtime: {self.vm.get_gestation_time()}\n")
        else:
            sb.append("#Gestationtime: not known at this moment.")
        sb.append("\n")
        sb.append(str(self.performed_tasks))
        sb.append("\n" + str(self.get_genome()))
        return "".join(sb)
