from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.lifespace.lattice2d_lifespace import Lattice2DLifeSpace
from physispy.log import Log


class LifeSpaceFactory:
    LIFE_SPACE_CLASS_NAME = "lifespace_class_name"

    @staticmethod
    def get_instance():
        cls_name = Configuration.get_property(LifeSpaceFactory.LIFE_SPACE_CLASS_NAME)
        if cls_name == "physis.core.lifespace.Lattice2DLifeSpace":
            return Lattice2DLifeSpace()
        Log.error(f"LifeSpace class not found: {cls_name}")
        return Lattice2DLifeSpace()
