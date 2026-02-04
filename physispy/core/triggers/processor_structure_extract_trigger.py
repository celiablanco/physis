from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.triggers.data_extract_trigger import DataExtractTrigger
from physispy.util.handy_methods import get_long_number_string
from physispy.log import Log


class ProcessorStructureExtractTrigger(DataExtractTrigger):
    def __init__(self) -> None:
        super().__init__()
        self.dir = ""
        self.population = None

    def set_parameters(self, params) -> None:
        self.dir = Configuration.get_physis_home() + "/" + next(params)

    def execute(self) -> None:
        try:
            from physispy.core.physis import PHYSIS

            if self.population is None:
                self.population = PHYSIS.get_instance().get_population()
            archs = {}
            insts = {}
            doma = 0
            domi = 0
            domarch = None
            dominst = None
            it = self.population.get_all_organism()
            while it.has_next():
                org = it.next()
                if org.is_alive():
                    procinfo = org.get_vm().get_processor_information()
                    archinfo = None
                    instsetinfo = None
                    for line in procinfo.splitlines():
                        if "@" in line:
                            archinfo = line
                        if "#" in line:
                            instsetinfo = line
                    if archinfo:
                        archs[archinfo] = archs.get(archinfo, 0) + 1
                        if archs[archinfo] > doma:
                            doma = archs[archinfo]
                            domarch = archinfo
                    if instsetinfo:
                        insts[instsetinfo] = insts.get(instsetinfo, 0) + 1
                        if insts[instsetinfo] > domi:
                            domi = insts[instsetinfo]
                            dominst = instsetinfo

            filename_arch = (
                f"{self.dir}/arch_distrib_{get_long_number_string(PHYSIS.get_instance().get_update_count(), 10)}"
            )
            with open(filename_arch, "w") as f:
                f.write(f"#DOMINANT: {doma} {domarch}\n")
                for k, v in archs.items():
                    f.write(f"{k}frequency:{v}\n")

            filename_inst = (
                f"{self.dir}/insts_distrib_{get_long_number_string(PHYSIS.get_instance().get_update_count(), 10)}"
            )
            with open(filename_inst, "w") as f:
                f.write(f"#DOMINANT: {domi} {dominst}\n")
                for k, v in insts.items():
                    f.write(f"{k}frequency:{v}\n")
        except Exception as exc:
            Log.error(exc)
        if self.is_periodical:
            self.adjust_periodical_schedule()

    def __str__(self) -> str:
        return f"Extract processor structure distribution snapshots to directory {self.dir}."
