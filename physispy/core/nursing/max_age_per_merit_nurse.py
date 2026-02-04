from __future__ import annotations

from physispy.core.nursing.nurse import Nurse
from physispy.log import Log


class MaxAgePerMeritNurse(Nurse):
    def place_new_born(self, newborn, oldorgs, inherited_length: int) -> None:
        chosen = None
        temp = None
        agepermerit = 0.0
        chosen_agepermerit = -10**12
        try:
            while oldorgs.has_next():
                temp = oldorgs.next()
                if not temp.is_alive():
                    chosen = temp
                    break
                merit = temp.get_merit()
                agepermerit = float("inf") if merit == 0 else temp.get_age() / float(merit)
                if agepermerit > chosen_agepermerit:
                    chosen = temp
                    chosen_agepermerit = agepermerit
            chosen.vivify(self._env().get_neighbour_randomly(chosen), newborn, inherited_length)
        except Exception as exc:
            Log.error(exc)

    @staticmethod
    def _env():
        from physispy.core.physis import PHYSIS

        return PHYSIS.environment
