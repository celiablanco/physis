const canvas = document.getElementById("grid");
const ctx = canvas.getContext("2d");
const ticksEl = document.getElementById("ticks");
const sizeEl = document.getElementById("size");
const modeEl = document.getElementById("mode");
const statusEl = document.getElementById("status");
const pauseBtn = document.getElementById("pauseBtn");
const resumeBtn = document.getElementById("resumeBtn");
const speedRange = document.getElementById("speedRange");
const speedValue = document.getElementById("speedValue");

let paused = false;
let lastFrame = null;
let controlState = { fps: Number(speedRange.value) };
speedValue.textContent = controlState.fps;
let socket = null;

function renderFrame(frame) {
  const { width, height, data, ticks, mode } = frame;
  if (!width || !height) return;

  if (!lastFrame || lastFrame.width !== width || lastFrame.height !== height) {
    canvas.width = width;
    canvas.height = height;
  }

  const imageData = ctx.createImageData(width, height);
  for (let i = 0; i < data.length; i++) {
    const v = Math.min(1, Math.max(0, data[i]));
    const idx = i * 4;
    const r = Math.floor(40 + v * 180);
    const g = Math.floor(30 + v * 220);
    const b = Math.floor(90 + (1 - v) * 120);
    imageData.data[idx] = r;
    imageData.data[idx + 1] = g;
    imageData.data[idx + 2] = b;
    imageData.data[idx + 3] = 255;
  }
  ctx.putImageData(imageData, 0, 0);

  ticksEl.textContent = ticks;
  sizeEl.textContent = `${width}x${height}`;
  modeEl.textContent = mode;
  lastFrame = frame;
}

function connect() {
  const protocol = location.protocol === "https:" ? "wss" : "ws";
  const ws = new WebSocket(`${protocol}://${location.host}/ws`);
  socket = ws;
  statusEl.textContent = "connecting";
  ws.onopen = () => {
    statusEl.textContent = "live";
    ws.send(
      JSON.stringify({
        type: "control",
        fps: controlState.fps,
      })
    );
  };
  ws.onmessage = (event) => {
    if (paused) return;
    const frame = JSON.parse(event.data);
    renderFrame(frame);
  };
  ws.onerror = () => {
    statusEl.textContent = "error";
  };
  ws.onclose = () => setTimeout(connect, 1000);
}

speedRange.addEventListener("input", () => {
  controlState.fps = Number(speedRange.value);
  speedValue.textContent = controlState.fps;
  if (socket && socket.readyState === WebSocket.OPEN) {
    socket.send(JSON.stringify({ type: "control", fps: controlState.fps }));
  }
});

pauseBtn.addEventListener("click", () => {
  paused = true;
});

resumeBtn.addEventListener("click", () => {
  paused = false;
});

connect();
