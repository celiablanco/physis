from __future__ import annotations

from physispy.core.config import Configuration
from physispy.log import Log


def _resolve_vm_class(classname: str):
    if classname == "mar.virtualmachine.MarVM":
        from physispy.mar.virtualmachine.mar_vm import MarVM

        return MarVM
    Log.error(f"VirtualMachine class not found: {classname}")
    return None


class VirtualMachineFactory:
    @staticmethod
    def get_vm():
        classname = Configuration.get_vm_class_name()
        vm_class = _resolve_vm_class(classname)
        if vm_class is None:
            return None
        return vm_class()

    @staticmethod
    def get_physis_vm(classname: str | None = None):
        if classname is None:
            classname = Configuration.get_vm_class_name()
        vm_class = _resolve_vm_class(classname)
        if vm_class is None:
            return None
        return vm_class()
