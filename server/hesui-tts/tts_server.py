import os
import re
import subprocess
import tempfile
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse


HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "8787"))

# Keep this tight; the endpoint is public.
DEFAULT_VOICE = "zh-CN-XiaoxiaoNeural"
ALLOWED_VOICES = {
    "zh-CN-XiaoxiaoNeural",
    "zh-CN-YunxiNeural",
    "zh-CN-XiaoyiNeural",
}

VOICE_RE = re.compile(r"^zh-CN-[A-Za-z]+Neural$")


def _pick_voice(raw: str | None) -> str:
    if not raw:
        return DEFAULT_VOICE
    voice = raw.strip()
    if voice in ALLOWED_VOICES:
        return voice
    if VOICE_RE.match(voice):
        # Allow other zh-CN neural voices if format matches.
        return voice
    return DEFAULT_VOICE


def _sanitize_text(raw: str | None) -> str:
    if not raw:
        return ""
    # Keep it short to avoid abuse and long synthesis.
    text = " ".join(raw.replace("\r", " ").replace("\n", " ").split()).strip()
    if len(text) > 220:
        text = text[:220]
    return text


def _edge_tts_exe() -> str:
    # Prefer venv install, fallback to PATH.
    venv = os.environ.get("VENV", "/opt/hesui-tts/venv")
    cand = os.path.join(venv, "bin", "edge-tts")
    if os.path.exists(cand):
        return cand
    return "edge-tts"


class Handler(BaseHTTPRequestHandler):
    server_version = "hesui-tts/1.0"

    def log_message(self, fmt: str, *args):
        # Reduce noise; nginx can log upstream status.
        return

    def do_GET(self):  # noqa: N802 - stdlib naming
        parsed = urlparse(self.path)
        if parsed.path == "/healthz":
            data = b"ok"
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return

        if parsed.path != "/tts":
            self.send_response(404)
            self.end_headers()
            return

        qs = parse_qs(parsed.query or "", keep_blank_values=False)
        voice = _pick_voice((qs.get("voice") or [None])[0])
        text = _sanitize_text((qs.get("text") or [None])[0])
        if not text:
            self.send_response(400)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"missing text")
            return

        exe = _edge_tts_exe()
        with tempfile.NamedTemporaryFile(prefix="hesui-tts-", suffix=".mp3", delete=False) as f:
            out_path = f.name

        try:
            # edge-tts writes mp3 when output file ends with .mp3
            subprocess.run(
                [exe, "--voice", voice, "--text", text, "--write-media", out_path],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=35,
            )

            with open(out_path, "rb") as rf:
                data = rf.read()
            if len(data) < 1024:
                raise RuntimeError("empty audio")

            self.send_response(200)
            self.send_header("Content-Type", "audio/mpeg")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except subprocess.TimeoutExpired:
            self.send_response(504)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"tts timeout")
        except Exception:
            self.send_response(500)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"tts failed")
        finally:
            try:
                os.unlink(out_path)
            except OSError:
                pass


def main() -> None:
    httpd = ThreadingHTTPServer((HOST, PORT), Handler)
    httpd.serve_forever()


if __name__ == "__main__":
    main()

