"""
Zero-Origin Face Prototype - standalone working model (Phase 1 from the JARVIS research).

Opens index.html in its own pywebview / WebView2 window, the same shell
Zero-Origin.exe uses, and exposes one Python call to the page:
get_telemetry() -> live CPU / RAM (and GPU line if nvidia-smi is present).

Run on Brian's PC:
    pip install pywebview psutil
    python app.py

Nothing here touches Zero-Origin.exe or the app in F:\\brian\\ody.
All blue, only blue.
"""

import os
import shutil
import subprocess
import sys

try:
    import psutil
except ImportError:
    psutil = None

import webview


class Api:
    def get_telemetry(self):
        if psutil is None:
            return {"ok": False, "reason": "psutil not installed"}
        gpu = None
        exe = shutil.which("nvidia-smi")
        if exe:
            try:
                out = subprocess.run(
                    [exe, "--query-gpu=utilization.gpu,memory.used,memory.total",
                     "--format=csv,noheader,nounits"],
                    capture_output=True, text=True, timeout=3,
                )
                parts = [p.strip() for p in out.stdout.strip().split(",")]
                if len(parts) == 3:
                    gpu = "GPU %s%% · VRAM %s/%s MiB" % (parts[0], parts[1], parts[2])
            except Exception:
                gpu = None
        return {
            "ok": True,
            "cpu": round(psutil.cpu_percent(interval=0.1)),
            "ram": round(psutil.virtual_memory().percent),
            "gpu": gpu,
        }


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    html = os.path.join(here, "index.html")
    if not os.path.exists(html):
        print("index.html not found next to app.py")
        sys.exit(1)
    webview.create_window(
        "Zero-Origin - Face Prototype",
        url="file://" + html.replace(os.sep, "/"),
        js_api=Api(),
        width=1100,
        height=880,
        background_color="#020814",
    )
    webview.start()


if __name__ == "__main__":
    main()
