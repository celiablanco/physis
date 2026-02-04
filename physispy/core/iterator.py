from __future__ import annotations

from typing import List


class DigitalOrganismIterator:
    def reset(self) -> None:
        raise NotImplementedError

    def has_next(self) -> bool:
        raise NotImplementedError

    def next(self):
        raise NotImplementedError

    def randomly(self):
        raise NotImplementedError


class ArrayDigitalOrganismIterator(DigitalOrganismIterator):
    def __init__(self, organisms: List) -> None:
        self.organisms = organisms
        self.index = 0

    def reset(self) -> None:
        self.index = 0

    def has_next(self) -> bool:
        return self.index < len(self.organisms)

    def next(self):
        if not self.has_next():
            raise StopIteration
        org = self.organisms[self.index]
        self.index += 1
        return org

    def randomly(self):
        if not self.organisms:
            return None
        from physispy.core.physis import PHYSIS

        if PHYSIS.environment is None:
            return self.organisms[0]
        return self.organisms[PHYSIS.environment.get_randomness().next_int(len(self.organisms))]


class Array2DDigitalOrganismIterator(DigitalOrganismIterator):
    def __init__(self, organisms_2d: List[List]) -> None:
        self.organisms_2d = organisms_2d
        self.x = 0
        self.y = 0

    def reset(self) -> None:
        self.x = 0
        self.y = 0

    def has_next(self) -> bool:
        return self.x < len(self.organisms_2d) and self.y < len(self.organisms_2d[0])

    def next(self):
        if not self.has_next():
            raise StopIteration
        org = self.organisms_2d[self.x][self.y]
        self.y += 1
        if self.y >= len(self.organisms_2d[0]):
            self.y = 0
            self.x += 1
        return org

    def randomly(self):
        if not self.organisms_2d:
            return None
        from physispy.core.physis import PHYSIS

        if PHYSIS.environment is None:
            return self.organisms_2d[0][0]
        return self.organisms_2d[
            PHYSIS.environment.get_randomness().next_int(len(self.organisms_2d))
        ][PHYSIS.environment.get_randomness().next_int(len(self.organisms_2d[0]))]
