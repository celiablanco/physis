from __future__ import annotations

import argparse

import uvicorn

from physispy.web.app import create_app
from physispy.core.config import Configuration


def main() -> None:
    parser = argparse.ArgumentParser(description="Physis web visualization (demo grid)")
    parser.add_argument("config", nargs="?", help="Path to configuration .props file")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    if args.config:
        Configuration.init(args.config)

    app = create_app(config_path=args.config)
    uvicorn.run(app, host=args.host, port=args.port, log_level="info")


if __name__ == "__main__":
    main()
