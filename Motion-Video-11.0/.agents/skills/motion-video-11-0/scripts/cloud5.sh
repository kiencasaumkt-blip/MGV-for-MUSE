#!/usr/bin/env bash
# Execute in the hosted Google Remote Agent terminal, outside the Git checkout.
set -euo pipefail
S="$(cd "$(dirname "$0")/.." && pwd)"
R="${MV11_FISH_HOME:-$HOME/.cache/MGV/Fish3}"
export MV11_FISH_HOME="$R"
export PATH="$R/venv/bin:$R/tools:$PATH"
export PLAYWRIGHT_BROWSERS_PATH="$R/browsers"
mkdir -p "$R/tools"
if [[ "${1:-}" == "--check" ]]; then
  python "$S/scripts/remote5.py"
  exit
fi
if [[ "${1:-}" != "--install" ]]; then
 echo 'Use --install for first setup after reviewing the Fish Audio Community License. --check reuses the environment.'
 exit 2
fi
if [[ "$(uname -sm)" != 'Linux x86_64' ]]; then echo 'Requires Linux x86_64'; exit 2; fi
for cmd in git uv curl; do command -v "$cmd" >/dev/null; done
if [[ ! -x "$R/venv/bin/python" ]]; then uv venv --python 3.12 "$R/venv"; fi
export VIRTUAL_ENV="$R/venv"
# Fetch CPU weights in parallel with the Python and media dependencies.
python "$S/scripts/fetch_fish5.py" >"$R/fetch.log" 2>&1 &
fetch_pid=$!
stop_fetch() {
 if [[ -n "${fetch_pid:-}" ]]; then kill "$fetch_pid" 2>/dev/null || true; fi
}
trap stop_fetch EXIT

if ! python -c 'import torch' 2>/dev/null; then uv pip install --index-url https://download.pytorch.org/whl/cpu torch; fi
uv pip install numpy scipy pillow soundfile psutil tqdm requests huggingface_hub faster-whisper==1.2.1 playwright imageio-ffmpeg
if ! command -v ffmpeg >/dev/null; then ln -s "$(python -c 'import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())')" "$R/tools/ffmpeg"; fi
if ! command -v ffprobe >/dev/null; then
 npm install --prefix "$R/ffprobe" --ignore-scripts --no-audit --no-fund @ffprobe-installer/linux-x64@5.2.0
 chmod +x "$R/ffprobe/node_modules/@ffprobe-installer/linux-x64/ffprobe"
 ln -s "$R/ffprobe/node_modules/@ffprobe-installer/linux-x64/ffprobe" "$R/tools/ffprobe"
fi
ffprobe -version >/dev/null
ffmpeg -version >/dev/null
python -m playwright install chromium --only-shell
if [[ ! -x "$R/audiocpp_server" ]]; then
 B="$R/cpu-0.9.7"
 mkdir -p "$B"
 if (cd "$B" && curl -fLsS --retry 3 https://github.com/0xShug0/audio.cpp/releases/download/v0.9.7/audio-v0.9.7-bin-ubuntu-x64-cpu-portable.tar.gz -o cpu.tgz &&
 echo '32b0e038296de3ebc4aff83d8b24d8cea4f620c9a7420cfacf1914895d7027f5  cpu.tgz' | sha256sum -c - && tar xzf cpu.tgz); then
  exe="$(find "$B" -type f -name audiocpp_server -print -quit)"
  if [[ -n "$exe" ]]; then chmod +x "$exe"; if "$exe" --list-devices --json >/dev/null; then ln -s "$exe" "$R/audiocpp_server"; fi; fi
 fi
 if [[ ! -x "$R/audiocpp_server" ]]; then
  if [[ ! -d "$R/audio.cpp/.git" ]]; then git clone --depth 1 -b v0.9.7 --recursive --shallow-submodules https://github.com/0xShug0/audio.cpp.git "$R/audio.cpp"; fi
  test "$(git -C "$R/audio.cpp" rev-parse HEAD)" = b913f2e4cfc731eb97712af5545d80f3dbd68cad
  cmake -S "$R/audio.cpp" -B "$R/build" -DCMAKE_BUILD_TYPE=Release -DENGINE_ENABLE_CUDA=OFF
  cmake --build "$R/build" --target audiocpp_server -j 3
  ln -s "$R/build/bin/audiocpp_server" "$R/audiocpp_server"
 fi
fi
"$R/audiocpp_server" --list-devices --json
if wait "$fetch_pid"; then :; else
 status=$?
 fetch_pid=""
 tail -10 "$R/fetch.log"
 exit "$status"
fi
fetch_pid=""
if [[ "${MV11_FETCH_WINDOW:-0}" != 0 && ! -e "$R/complete-weights5" ]]; then
 touch "$R/complete-weights5"
 echo 'RESUME_SETUP: weights fetched. Repeat --install in this project to finish.'
 exit 75
fi
python "$S/scripts/setup_fish5.py" --install
python - <<'PY'
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True)
 print('Chromium',b.version);b.close()
from faster_whisper import WhisperModel
WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
PY
printf 'export MV11_FISH_HOME=%q\nexport PATH=%q:$PATH\nexport PLAYWRIGHT_BROWSERS_PATH=%q\n' "$R" "$R/venv/bin:$R/tools" "$R/browsers" > "$R/activate.sh"
echo "Ready. In each new shell run: source $R/activate.sh"
