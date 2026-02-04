from __future__ import annotations

from physispy.core.config import Configuration
from physispy.core.nursing.max_age_per_merit_nurse import MaxAgePerMeritNurse
from physispy.core.nursing.oldest_nurse import OldestNurse
from physispy.log import Log


class NurseFactory:
    @staticmethod
    def get_nurse():
        Log.status("Trying to instantiate Nurse...")
        classname = Configuration.get_nurse_class_name()
        if classname == "physis.core.nursing.MaxAgePerMeritNurse":
            nurse = MaxAgePerMeritNurse()
        elif classname == "physis.core.nursing.OldestNurse":
            nurse = OldestNurse()
        else:
            Log.error(f"Nurse class not found: {classname}")
            nurse = MaxAgePerMeritNurse()
        Log.status(f"NURSE: {classname}")
        return nurse
