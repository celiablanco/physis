from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.triggers.trigger_factory import TriggerFactory
from physispy.log import Log


class Triggers:
    TRIGGER_FILE = "trigger_file"

    def __init__(self) -> None:
        self.triggers = []
        self.load_triggers(Configuration.get_physis_home() + Configuration.get_property(self.TRIGGER_FILE))

    def process_actual_triggers(self, update_count: int) -> None:
        i = 0
        while i < len(self.triggers):
            trigger = self.triggers[i]
            if trigger and trigger.should_be_executed(update_count):
                trigger.execute()
                Log.status(f"update {update_count}. executed trigger: {trigger}")
                if trigger.should_be_removed():
                    self.remove_trigger(i)
                    continue
            i += 1

    def add_trigger(self, trigger) -> None:
        if trigger is None:
            return
        self.triggers.append(trigger)
        Log.status(f"Added trigger: {trigger}")

    def remove_trigger(self, index: int) -> None:
        Log.status(f"Trigger removed: {self.triggers[index]}")
        self.triggers.pop(index)

    def load_triggers(self, filename: str) -> None:
        try:
            Log.status(f"Loading triggers from file: {filename}")
            with open(filename, "r") as f:
                for line in f:
                    if line.strip().startswith("#"):
                        continue
                    if line.strip() == "":
                        continue
                    self.add_trigger(TriggerFactory.get_trigger(line.strip()))
        except Exception as exc:
            Log.error(exc)
