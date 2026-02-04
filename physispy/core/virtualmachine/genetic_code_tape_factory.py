from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.virtualmachine.cell_genetic_code_tape import CellGeneticCodeTape
from physispy.core.virtualmachine.soup_genetic_code_tape import SoupGeneticCodeTape
from physispy.log import Log


class GeneticCodeTapeFactory:
    POOL_SIZE = "pool_size"
    is_cell = False

    @classmethod
    def init(cls) -> None:
        tmp = Configuration.get_property(cls.POOL_SIZE)
        if tmp is not None:
            try:
                pool_size = int(tmp)
                SoupGeneticCodeTape.pool = [0] * pool_size
                SoupGeneticCodeTape.attributes = [0] * pool_size
            except ValueError as exc:
                Log.error(exc)
        else:
            cls.is_cell = True

    @classmethod
    def get_genetic_code_tape(cls, filename: str | None = None, code=None, attribs=None):
        if cls.is_cell:
            if filename is not None:
                return CellGeneticCodeTape(filename)
            return CellGeneticCodeTape(code, attribs)
        if filename is not None:
            return SoupGeneticCodeTape(filename)
        return None
