from __future__ import annotations

from typing import Dict

from physispy.core.config import Configuration
from physispy.core.genotype.genome_data import GenomeData
from physispy.core.virtualmachine.instruction_set import InstructionSet
from physispy.log import Log


class GeneBank:
    BIRTH_THRESHOLD = "birth_threshold"
    SPAWN_THRESHOLD = "spawn_threshold"
    OUTPUT_FILE = "gene_bank_output_file"
    EXPIRATION_TIME = "expiration_time"
    FOSSIL_TIME = "fossil_time"

    bank: Dict[object, GenomeData] = {}
    prev_seq = 0

    @classmethod
    def register(cls, parent, child) -> None:
        from physispy.core.physis import PHYSIS

        current_update = PHYSIS.get_instance().get_update_count()
        # parent
        if parent in cls.bank:
            gd = cls.bank[parent]
            gd.increase_number_of_spawns()
            gd.set_last_touch(current_update)
        else:
            gd = GenomeData(current_update)
            gd.set_name(f"{parent.size()}_{cls.get_next_sequence()}")
            gd.set_last_touch(current_update)
            cls.bank[parent] = gd

        # child
        if child in cls.bank:
            gd = cls.bank[child]
            gd.increase_number_of_births()
            gd.set_last_touch(current_update)
        else:
            gd = GenomeData(current_update, parent)
            gd.set_name(f"{child.size()}_{cls.get_next_sequence()}")
            gd.set_last_touch(current_update)
            cls.bank[child] = gd

        if len(cls.bank) >= Configuration.get_gene_bank_max_size():
            cls.write_fossils()

    @classmethod
    def get_genome_name(cls, g) -> str | None:
        if g not in cls.bank:
            return None
        return cls.bank[g].get_name()

    @classmethod
    def print_as_text(cls) -> None:
        try:
            filename = (
                Configuration.get_physis_home()
                + Configuration.get_property(cls.OUTPUT_FILE)
                + "_"
                + InstructionSet.get_instance().get_name()
                + "_"
                + Log.get_timestamp()
                + ".dat"
            )
            with open(filename, "w") as f:
                f.write(f"Size: {len(cls.bank)}\n")
                for genome, data in cls.bank.items():
                    f.write(f"\n{data}\n{genome}\n")
        except Exception as exc:
            Log.error(exc)

    @classmethod
    def write_fossils(cls) -> None:
        try:
            from physispy.core.physis import PHYSIS

            current_update = PHYSIS.get_instance().get_update_count()
            Log.status(f"Genebank full, automatic processing started at time:{current_update}")
            Log.status(f"Genebank size before cleaning up: {len(cls.bank)}")
            spawn_threshold = int(Configuration.get_property(cls.SPAWN_THRESHOLD))
            expiration_time = int(Configuration.get_property(cls.EXPIRATION_TIME))
            fossil_time = int(Configuration.get_property(cls.FOSSIL_TIME))
            Log.status(
                f"Expiration time: {expiration_time} Fossil time:{fossil_time} Spawn threshold: {spawn_threshold}"
            )
            filename = (
                Configuration.get_physis_home()
                + Configuration.get_property(cls.OUTPUT_FILE)
                + "_"
                + InstructionSet.get_instance().get_name()
                + str(current_update)
                + ".dat"
            )
            removed = 0
            written = 0
            with open(filename, "a") as f:
                for key in list(cls.bank.keys()):
                    gd = cls.bank[key]
                    number_of_spawns = gd.get_number_of_spawns()
                    if gd.is_expired(expiration_time, current_update) and number_of_spawns < spawn_threshold:
                        del cls.bank[key]
                        removed += 1
                    elif gd.is_fossil(fossil_time, current_update):
                        f.write(f"{cls.bank[key]}\n{key}")
                        del cls.bank[key]
                        written += 1
            Log.status(f"Removed: {removed} Written:{written}\n")
            Log.status(f"Genebank size after cleaning up: {len(cls.bank)}")
            Log.print_memory_info()
            Log.status("\n")
        except Exception as exc:
            Log.error(exc)

    @classmethod
    def get_next_sequence(cls) -> str:
        seq = cls.prev_seq
        cls.prev_seq += 1
        return str(seq)

    @classmethod
    def is_empty(cls) -> bool:
        return len(cls.bank) == 0
