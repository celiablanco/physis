from __future__ import annotations


class LifeSpace:
    def get_all_organisms(self):
        raise NotImplementedError

    def get_some_organisms(self, percentage: float):
        raise NotImplementedError

    def get_region(self, percentage: float):
        raise NotImplementedError

    def get_organism_randomly(self):
        raise NotImplementedError

    def get_neighbours(self, digorg):
        raise NotImplementedError

    def get_size(self) -> int:
        raise NotImplementedError

    def inject_genome(self, ct) -> None:
        raise NotImplementedError
