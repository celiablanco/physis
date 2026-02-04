from __future__ import annotations

import argparse

from physispy.core.physis import PHYSIS
from physispy.log import Log


def main() -> None:
    parser = argparse.ArgumentParser(description="Physis (Python port) bootstrap")
    parser.add_argument("config", help="Path to configuration .props file")
    args = parser.parse_args()

    Log.status(Log.get_full_timestamp())
    PHYSIS.set_config_file_name(args.config)
    physis = PHYSIS.get_instance()
    physis.start()
    physis.join()


if __name__ == "__main__":
    main()
