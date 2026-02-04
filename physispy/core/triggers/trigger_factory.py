from __future__ import annotations

from physispy.core.triggers.change_task_bonuses_trigger import ChangeTaskBonusesTrigger
from physispy.core.triggers.disaster_trigger import DisasterTrigger
from physispy.core.triggers.dominant_extract_trigger import DominantExtractTrigger
from physispy.core.triggers.genetic_snapshot_trigger import GeneticSnapshotTrigger
from physispy.core.triggers.organism_extract_trigger import OrganismExtractTrigger
from physispy.core.triggers.processor_structure_extract_trigger import ProcessorStructureExtractTrigger
from physispy.core.triggers.parameter_trigger import ParameterTrigger
from physispy.log import Log


class TriggerFactory:
    @staticmethod
    def get_trigger(trigger_data: str):
        tokens = iter(trigger_data.split())
        class_token = next(tokens)
        class_name = class_token + "Trigger"
        mapping = {
            "ChangeTaskBonusesTrigger": ChangeTaskBonusesTrigger,
            "DisasterTrigger": DisasterTrigger,
            "DominantExtractTrigger": DominantExtractTrigger,
            "GeneticSnapshotTrigger": GeneticSnapshotTrigger,
            "OrganismExtractTrigger": OrganismExtractTrigger,
            "ProcessorStructureExtractTrigger": ProcessorStructureExtractTrigger,
            "ParameterTrigger": ParameterTrigger,
        }
        if class_name not in mapping:
            Log.error(f"Trigger class not found: {class_name}")
            return None
        trigger = mapping[class_name]()
        trigger.initialize(tokens)
        return trigger
