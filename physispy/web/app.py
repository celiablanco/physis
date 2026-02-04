from __future__ import annotations

import asyncio
import json
from dataclasses import dataclass
from threading import Thread, Event, Lock
from pathlib import Path
from typing import AsyncGenerator, Optional

import numpy as np
from fastapi import FastAPI, WebSocket
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles

from physispy.core.config import Configuration
from physispy.log import Log


@dataclass
class GridConfig:
    width: int
    height: int
    view_mode: str = "fitness"
    max_payload: int = 150  # max dimension for streaming


class DemoGrid:
    def __init__(self, cfg: GridConfig) -> None:
        self.cfg = cfg
        self.ticks = 0
        self.grid = np.zeros((cfg.height, cfg.width), dtype=np.float32)
        self.rng = np.random.default_rng(1234)

    def step(self) -> None:
        # Demo dynamics: diffuse + noise + a moving wave
        self.ticks += 1
        noise = self.rng.random(self.grid.shape).astype(np.float32)
        self.grid = 0.96 * self.grid + 0.04 * noise
        x = (np.arange(self.cfg.width, dtype=np.float32) + self.ticks) / 15.0
        wave = (np.sin(x) + 1.0) * 0.5
        self.grid[self.ticks % self.cfg.height, :] = wave

    def snapshot(self) -> np.ndarray:
        return self.grid


def downsample(grid: np.ndarray, max_dim: int) -> np.ndarray:
    h, w = grid.shape
    if max(h, w) <= max_dim:
        return grid
    scale = max(h / max_dim, w / max_dim)
    new_h = max(1, int(h / scale))
    new_w = max(1, int(w / scale))
    y_idx = (np.linspace(0, h - 1, new_h)).astype(int)
    x_idx = (np.linspace(0, w - 1, new_w)).astype(int)
    return grid[np.ix_(y_idx, x_idx)]


def create_app(config_path: Optional[str] = None) -> FastAPI:
    app = FastAPI()

    static_dir = Path(__file__).parent / "static"
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

    class SnapshotWorker(Thread):
        def __init__(self, grid_cfg: GridConfig, interval: float = 0.1) -> None:
            super().__init__(daemon=True)
            self.grid_cfg = grid_cfg
            self.interval = interval
            self.stop_event = Event()
            self.lock = Lock()
            self.latest = None

        def run(self) -> None:
            while not self.stop_event.is_set():
                grid = build_population_grid(self.grid_cfg)
                snap = downsample(grid, self.grid_cfg.max_payload)
                with self.lock:
                    self.latest = snap
                if self.stop_event.wait(self.interval):
                    break

        def stop(self) -> None:
            self.stop_event.set()

        def get_latest(self):
            with self.lock:
                return None if self.latest is None else self.latest.copy()

    core_active = False
    snapshot_worker = None
    if config_path:
        from physispy.core.physis import PHYSIS

        PHYSIS.set_config_file_name(config_path)
        physis = PHYSIS.get_instance()
        physis.start()
        core_active = True
        snapshot_worker = SnapshotWorker(load_grid_config(), interval=0.2)
        snapshot_worker.start()

    @app.get("/")
    def index() -> HTMLResponse:
        html = (static_dir / "index.html").read_text()
        return HTMLResponse(html)

    @app.get("/favicon.ico")
    def favicon() -> FileResponse:
        return FileResponse(static_dir / "favicon.svg", media_type="image/svg+xml")

    @app.websocket("/ws")
    async def websocket_endpoint(ws: WebSocket) -> None:
        await ws.accept()

        grid_cfg = load_grid_config()
        grid = DemoGrid(grid_cfg)
        control = {"fps": 60}

        async def receive_controls() -> None:
            while True:
                msg = await ws.receive_text()
                try:
                    data = json.loads(msg)
                except json.JSONDecodeError:
                    continue
                if data.get("type") == "control":
                    if "fps" in data:
                        control["fps"] = max(1, int(data["fps"]))

        receiver = asyncio.create_task(receive_controls())
        try:
            while True:
                if core_active:
                    snap = snapshot_worker.get_latest()
                    if snap is None:
                        snap = downsample(build_population_grid(grid_cfg), grid_cfg.max_payload)
                else:
                    grid.step()
                    snap = downsample(grid.snapshot(), grid_cfg.max_payload)
                ticks = grid.ticks
                if core_active:
                    from physispy.core.physis import PHYSIS

                    ticks = PHYSIS.get_instance().get_update_count()
                payload = {
                    "width": int(snap.shape[1]),
                    "height": int(snap.shape[0]),
                    "ticks": ticks,
                    "mode": grid_cfg.view_mode,
                    "data": snap.flatten().tolist(),
                }
                await ws.send_text(json.dumps(payload))
                await asyncio.sleep(1.0 / max(1, control["fps"]))
        except Exception as exc:
            Log.error(repr(exc))
            return
        finally:
            receiver.cancel()

    return app


def load_grid_config() -> GridConfig:
    x_size = int(Configuration.get_property("2Dlattice_xsize") or 100)
    y_size = int(Configuration.get_property("2Dlattice_ysize") or 100)
    return GridConfig(width=x_size, height=y_size)

def build_population_grid(cfg: GridConfig) -> np.ndarray:
    from physispy.core.physis import PHYSIS

    physis = PHYSIS.get_instance()
    pop = physis.get_population()
    it = pop.get_all_organism()
    it.reset()
    grid = np.zeros((cfg.height, cfg.width), dtype=np.float32)
    if cfg.view_mode == "merit":
        max_val = pop.get_max_merit_ever_reached()
        min_val = 0
        getter = lambda o: o.get_merit()
    elif cfg.view_mode == "age":
        max_val = pop.get_max_age_ever_reached()
        min_val = 0
        getter = lambda o: o.get_age()
    else:
        max_val = pop.get_max_fitness_ever_reached()
        min_val = 0.0
        getter = lambda o: o.get_fitness()

    denom = (max_val - min_val) if (max_val - min_val) != 0 else 1.0
    for x in range(cfg.width):
        for y in range(cfg.height):
            if not it.has_next():
                break
            dorg = it.next()
            if dorg.is_fertile():
                val = (getter(dorg) - min_val) / denom
                grid[y, x] = float(max(0.0, min(1.0, val)))
            elif dorg.is_alive():
                grid[y, x] = 0.2
            else:
                grid[y, x] = 0.0
    return grid


def main(config_path: Optional[str] = None) -> FastAPI:
    if config_path:
        Configuration.init(config_path)
    else:
        Log.status("No config file provided; using defaults.")
    return create_app(config_path=config_path)


app = create_app()
