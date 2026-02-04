from __future__ import annotations

from physispy.core.nursing.nurse import Nurse
from physispy.log import Log


class OldestNurse(Nurse):
    def place_new_born(self, newborn, oldorgs, inherited_length: int) -> None:
        chosen = None
        temp = None
        try:
            chosen = oldorgs.next()
            if chosen.is_alive():
                while oldorgs.has_next():
                    temp = oldorgs.next()
                    if not temp.is_alive():
                        chosen = temp
                        break
                    if temp.get_age() > chosen.get_age():
                        chosen = temp
            chosen.vivify(self._env().get_neighbour_randomly(chosen), newborn, inherited_length)
        except Exception as exc:
            Log.error(exc)

    @staticmethod
    def _env():
        from physispy.core.physis import PHYSIS

        return PHYSIS.environment
