from __future__ import annotations


class Merit:
    def __init__(self) -> None:
        self.bonus_multiplier = 1.0
        self.effective_length = 0

    def calculate_fitness(self, gestation_time: int) -> float:
        return (self.effective_length * self.bonus_multiplier) / gestation_time

    def get_merit_value(self) -> int:
        return int(self.effective_length * self.bonus_multiplier)

    def set_effective_length(self, effective_length: int) -> None:
        self.effective_length = effective_length

    def get_effective_length(self) -> int:
        return self.effective_length

    def set_bonus_multiplier(self, bonus_multiplier: float) -> None:
        self.bonus_multiplier = bonus_multiplier

    def multiply_bonus(self, bonus_multiplier: float) -> None:
        self.bonus_multiplier *= bonus_multiplier

    def get_bonus_multiplier(self) -> float:
        return self.bonus_multiplier
