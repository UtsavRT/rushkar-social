#!/usr/bin/env bash
# One-time setup per machine/session: Python packages + the Kokoro voice model (Apache-2.0, ~120 MB, from GitHub).
set -e
cd "$(dirname "$0")"
pip install -q kokoro-onnx==0.4.9 soundfile numpy pillow --break-system-packages 2>/dev/null || pip install -q kokoro-onnx==0.4.9 soundfile numpy pillow
mkdir -p models
for f in kokoro-v1.0.int8.onnx voices-v1.0.bin; do
  [ -s "models/$f" ] || curl -sSL -o "models/$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
command -v ffmpeg >/dev/null || { echo "ffmpeg is required"; exit 1; }
echo "setup ok"
