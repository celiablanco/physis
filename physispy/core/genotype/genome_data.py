from __future__ import annotations


class GenomeData:
    def __init__(self, timestamp: int, parent=None) -> None:
        self.name = None
        self.number_of_births = 1
        self.number_of_spawns = 0
        self.timestamp = timestamp
        self.last_touched = timestamp
        self.parent = parent

    def increase_number_of_spawns(self) -> None:
        self.number_of_spawns += 1

    def increase_number_of_births(self) -> None:
        self.number_of_births += 1

    def get_number_of_spawns(self) -> int:
        return self.number_of_spawns

    def get_number_of_births(self) -> int:
        return self.number_of_births

    def set_name(self, new_name: str) -> None:
        self.name = new_name

    def get_name(self) -> str:
        return self.name

    def set_last_touch(self, current_update: int) -> None:
        self.last_touched = current_update

    def is_fossil(self, fossil_time: int, current: int) -> bool:
        return fossil_time < (current - self.last_touched)

    def is_expired(self, expiration_time: int, current: int) -> bool:
        return expiration_time < (current - self.timestamp)

    def __str__(self) -> str:
        if self.last_touched != self.timestamp:
            return (
                f"Name: {self.name}#\nBirths: {self.number_of_births}\n"
                f"Spawns: {self.number_of_spawns}\nCreated:{self.timestamp}"
                f"\nLast life sign:{self.last_touched}\nLifetime: {self.last_touched - self.timestamp}\n"
            )
        return (
            f"Name: {self.name}#\nBirths: {self.number_of_births}\n"
            f"Spawns: {self.number_of_spawns}\nCreated:{self.timestamp}\nOnly appeared once.\n"
        )
