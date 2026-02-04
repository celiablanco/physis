from __future__ import annotations

from pathlib import Path
from typing import Dict

from physispy.log import Log


class Configuration:
    MAX_NUMBER_OF_UPDATES = "max_number_of_updates"
    AVERAGE_TIME_SLICE = "average_time_slice"
    MIN_ALLOCATION_RATIO = "min_allocation_ratio"
    MAX_ALLOCATION_RATIO = "max_allocation_ratio"
    MIN_PROLIFERATION_RATIO = "min_proliferation_ratio"
    VM_CLASS_NAME = "virtual_machine_class_name"
    NURSE_CLASS_NAME = "nurse_class_name"
    GENE_BANK_ENABLED = "gene_bank_enabled"
    GENE_BANK_MAXSIZE = "gene_bank_max_size"
    MAX_NUMBER_OF_TASKS = "max_number_of_tasks"
    PHYSIS_HOME = "physis_home"

    props: Dict[str, str] = {}

    maximum_number_of_updates: int = 0
    average_time_slice: int = 0
    min_allocation_ratio: float = 0.0
    max_allocation_ratio: float = 0.0
    min_proliferation_ratio: float = 0.0
    vm_class_name: str = ""
    gene_bank_enabled: bool = False
    gene_bank_max_size: int = 0
    max_number_of_tasks: int = 0
    physis_home: str = ""
    max_task_size: int = 0

    @classmethod
    def init(cls, config_file: str) -> None:
        Log.status("LOADED PARAMETERS: ")
        path = Path(config_file)
        if not path.is_file():
            Log.error(f"Error while reading configuration file: {config_file}")
            raise FileNotFoundError(config_file)
        cls.props = cls._load_properties(path)

        cls.set_max_number_of_updates(int(cls.props[cls.MAX_NUMBER_OF_UPDATES]))
        cls.set_average_time_slice(int(cls.props[cls.AVERAGE_TIME_SLICE]))
        cls.set_min_allocation_ratio(float(cls.props[cls.MIN_ALLOCATION_RATIO]))
        cls.set_max_allocation_ratio(float(cls.props[cls.MAX_ALLOCATION_RATIO]))
        cls.set_min_proliferation_ratio(float(cls.props[cls.MIN_PROLIFERATION_RATIO]))
        cls.set_vm_class_name(cls.props[cls.VM_CLASS_NAME])
        cls.set_gene_bank_enabled(cls.props.get(cls.GENE_BANK_ENABLED, "false").lower() == "true")
        cls.set_gene_bank_max_size(int(cls.props.get(cls.GENE_BANK_MAXSIZE, "0")))
        if cls.props.get(cls.MAX_NUMBER_OF_TASKS) is not None:
            cls.set_max_number_of_tasks(int(cls.props[cls.MAX_NUMBER_OF_TASKS]))
        cls.set_physis_home(cls.props[cls.PHYSIS_HOME])

    @staticmethod
    def _load_properties(path: Path) -> Dict[str, str]:
        props: Dict[str, str] = {}
        for line in path.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            key, value = line.split("=", 1)
            props[key.strip()] = value.strip()
        return props

    @classmethod
    def get_property(cls, paramname: str) -> str | None:
        return cls.props.get(paramname)

    @classmethod
    def does_exist_property(cls, paramname: str) -> bool:
        return cls.props.get(paramname) is not None

    @classmethod
    def set_max_number_of_updates(cls, max_updates: int) -> None:
        cls.maximum_number_of_updates = max_updates
        Log.status(f"Maximum number of updates = {max_updates}")

    @classmethod
    def get_max_number_of_updates(cls) -> int:
        return cls.maximum_number_of_updates

    @classmethod
    def set_average_time_slice(cls, avg_time_slice: int) -> None:
        cls.average_time_slice = avg_time_slice
        Log.status(f"Average time slice = {avg_time_slice}")

    @classmethod
    def get_average_time_slice(cls) -> int:
        return cls.average_time_slice

    @classmethod
    def set_min_allocation_ratio(cls, min_alloc_ratio: float) -> None:
        cls.min_allocation_ratio = min_alloc_ratio
        Log.status(f"Minimum allocation ratio = {min_alloc_ratio}")

    @classmethod
    def get_min_allocation_ratio(cls) -> float:
        return cls.min_allocation_ratio

    @classmethod
    def set_max_allocation_ratio(cls, max_alloc_ratio: float) -> None:
        cls.max_allocation_ratio = max_alloc_ratio
        Log.status(f"Maximum allocation ratio = {max_alloc_ratio}")

    @classmethod
    def get_max_allocation_ratio(cls) -> float:
        return cls.max_allocation_ratio

    @classmethod
    def set_min_proliferation_ratio(cls, min_proli_ratio: float) -> None:
        cls.min_proliferation_ratio = min_proli_ratio
        Log.status(f"Minimum proliferation ratio = {min_proli_ratio}")

    @classmethod
    def get_min_proliferation_ratio(cls) -> float:
        return cls.min_proliferation_ratio

    @classmethod
    def set_max_task_size(cls, max_task: int) -> None:
        cls.max_task_size = max_task
        Log.status(f"Maximum task size set to {max_task}")

    @classmethod
    def get_max_task_size(cls) -> int:
        return cls.max_task_size

    @classmethod
    def set_max_number_of_tasks(cls, max_num_of_tasks: int) -> None:
        cls.max_number_of_tasks = max_num_of_tasks
        Log.status(f"Maximum number of tasks set to {max_num_of_tasks}")

    @classmethod
    def get_max_number_of_tasks(cls) -> int:
        return cls.max_number_of_tasks

    @classmethod
    def set_vm_class_name(cls, vm_name: str) -> None:
        cls.vm_class_name = vm_name
        Log.status(f"VM class name = {vm_name}")

    @classmethod
    def get_vm_class_name(cls) -> str:
        return cls.vm_class_name

    @classmethod
    def get_nurse_class_name(cls) -> str | None:
        return cls.props.get(cls.NURSE_CLASS_NAME)

    @classmethod
    def set_gene_bank_enabled(cls, enabled: bool) -> None:
        cls.gene_bank_enabled = enabled
        if enabled:
            Log.status("Genebank enabled.")
        else:
            Log.status("Genebank disabled")

    @classmethod
    def is_gene_bank_enabled(cls) -> bool:
        return cls.gene_bank_enabled

    @classmethod
    def set_gene_bank_max_size(cls, size: int) -> None:
        cls.gene_bank_max_size = size

    @classmethod
    def get_gene_bank_max_size(cls) -> int:
        return cls.gene_bank_max_size

    @classmethod
    def set_physis_home(cls, home: str) -> None:
        if home.endswith(("/", "\\")):
            cls.physis_home = home
        else:
            cls.physis_home = home + "/"

    @classmethod
    def get_physis_home(cls) -> str:
        return cls.physis_home

    @staticmethod
    def get_version() -> str:
        return "Physis 0.7 Codename:ECAL2003"
