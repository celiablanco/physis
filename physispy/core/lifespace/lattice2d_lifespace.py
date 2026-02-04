from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.iterator import Array2DDigitalOrganismIterator, ArrayDigitalOrganismIterator
from physispy.core.lifespace.lifespace import LifeSpace
from physispy.core.lifespace.position_info_2d import PositionInfo2DLattice
from physispy.core.digital_organism import DigitalOrganismImpl
from physispy.log import Log


class Lattice2DLifeSpace(LifeSpace):
    X_SIZE = "2Dlattice_xsize"
    Y_SIZE = "2Dlattice_ysize"

    def __init__(self, x_size: int | None = None, y_size: int | None = None) -> None:
        try:
            if x_size is None:
                x_size = int(Configuration.get_property(self.X_SIZE))
            if y_size is None:
                y_size = int(Configuration.get_property(self.Y_SIZE))
            self.x_size = x_size
            self.y_size = y_size
            self.lifespace = []
            for i in range(self.x_size):
                col = []
                for j in range(self.y_size):
                    org = DigitalOrganismImpl()
                    org.set_position_info(PositionInfo2DLattice(i, j))
                    col.append(org)
                self.lifespace.append(col)
            self.neighbours = [None] * 8
            self.neighbour_iterator = ArrayDigitalOrganismIterator(self.neighbours)
            self.rnd = self._env().get_randomness()
        except Exception as exc:
            Log.error(exc)

    def inject_genome(self, ct) -> None:
        try:
            x_position = self.rnd.next_int(len(self.lifespace))
            y_position = self.rnd.next_int(len(self.lifespace[0]))
            self.lifespace[x_position][y_position].vivify(
                self.get_neighbours(self.lifespace[x_position][y_position]).randomly(),
                ct,
                Configuration.get_average_time_slice(),
            )
        except Exception as exc:
            Log.error(exc)

    def get_all_organisms(self):
        return Array2DDigitalOrganismIterator(self.lifespace)

    def get_neighbours(self, digorg):
        try:
            pos = digorg.get_position_info()
            x = pos.x
            y = pos.y
            self.neighbours[0] = self.lifespace[(x - 1) % self.x_size][(y - 1) % self.y_size]
            self.neighbours[1] = self.lifespace[x % self.x_size][(y - 1) % self.y_size]
            self.neighbours[2] = self.lifespace[(x + 1) % self.x_size][(y - 1) % self.y_size]
            self.neighbours[3] = self.lifespace[(x - 1) % self.x_size][y % self.y_size]
            self.neighbours[4] = self.lifespace[(x + 1) % self.x_size][y % self.y_size]
            self.neighbours[5] = self.lifespace[(x - 1) % self.x_size][(y + 1) % self.y_size]
            self.neighbours[6] = self.lifespace[x % self.x_size][(y + 1) % self.y_size]
            self.neighbours[7] = self.lifespace[(x + 1) % self.x_size][(y + 1) % self.y_size]
            self.neighbour_iterator.reset()
        except Exception as exc:
            Log.error(exc)
        return self.neighbour_iterator

    def get_organism_randomly(self):
        return self.lifespace[self.rnd.next_int(self.x_size)][self.rnd.next_int(self.y_size)]

    def get_size(self) -> int:
        return self.x_size * self.y_size

    def get_some_organisms(self, percentage: float):
        n = int(round(self.get_size() * percentage))
        orgs = [self.get_organism_randomly() for _ in range(n)]
        return ArrayDigitalOrganismIterator(orgs)

    def get_region(self, percentage: float):
        return None

    @staticmethod
    def _env():
        from physispy.core.physis import PHYSIS

        return PHYSIS.environment
