"""JavaScript kursining yangi mavzularini (106+) yig'uvchi.

Mavzular shu papkadagi jNNN.py fayllarida. Misollar haqiqatan bajariladi:
  * `files` da index.html bo'lsa — haqiqiy brauzerda (Edge yoki Chrome, oynasiz rejim), mahalliy sinov serveri orqali;
  * aks holda — Node.js da.
console.log/alert chiqishi darsdagi natija bilan solishtiriladi. Natijalar kesh.json da saqlanadi (kod o'zgarmasa qayta ishga tushirilmaydi).
Eski mavzular (1–105) o'zgarmaydi va tartibi saqlanadi.

    backend\\.venv\\Scripts\\python.exe -X utf8 tools\\js_course\\build_js.py
"""
import base64
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "python_course"))

import build as core  # noqa: E402  (umumiy yig'uvchi)

KESH_FAYL = HERE / "kesh.json"
KESH = json.loads(KESH_FAYL.read_text(encoding="utf8")) if KESH_FAYL.exists() else {}
BRAUZERLAR = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/usr/bin/google-chrome", "/usr/bin/chromium",
]

# ---------------------------------------------------------------- sinov serveri
SAHIFALAR: dict[str, tuple[str, str]] = {}
NATIJA: list[str] = []
KELDI = threading.Event()

OLDI = """<script>
window.__o=[];(()=>{const f=(v,ich)=>typeof v==='string'?(ich?JSON.stringify(v):v):typeof v==='function'?'[Function: '+(v.name||'anonim')+']':v instanceof Error?v.name+': '+v.message:v instanceof Element?'<'+v.tagName.toLowerCase()+(v.id?'#'+v.id:'')+'>':Array.isArray(v)?'['+v.map(x=>f(x,1)).join(', ')+']':v&&typeof v==='object'&&(Object.getPrototypeOf(v)===Object.prototype||Object.getPrototypeOf(v)===null)?'{'+Object.entries(v).map(([k,x])=>k+': '+f(x,1)).join(', ')+'}':v instanceof Map?'Map('+v.size+')':v instanceof Set?'Set('+v.size+')':String(v);
for(const n of ['log','warn','error','info'])console[n]=(...a)=>__o.push(a.map(x=>f(x)).join(' '));
window.alert=m=>__o.push('[alert] '+m);window.confirm=m=>{__o.push('[confirm] '+m);return true};window.prompt=(m,d)=>{__o.push('[prompt] '+m);return d??''};
addEventListener('error',e=>{if(e.error||e.message)__o.push('\\u0001'+(e.error?e.error.name+': '+e.error.message:e.message))});
addEventListener('unhandledrejection',e=>{const r=e.reason;__o.push('\\u0001'+(r instanceof Error?r.name+': '+r.message:'Promise: '+r))});
addEventListener('load',()=>setTimeout(()=>{navigator.sendBeacon('/__natija',new Blob([__o.join('\\n')],{type:'text/plain'}))},KUTISH))})();
</script>"""


class Server(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a):
        pass

    def _yubor(self, kod, matn, turi="application/json; charset=utf-8", **bosh):
        b = matn if isinstance(matn, bytes) else matn.encode("utf8")
        self.send_response(kod)
        self.send_header("Content-Type", turi)
        self.send_header("Content-Length", str(len(b)))
        for k, v in bosh.items():
            self.send_header(k.replace("_", "-"), v)
        self.end_headers()
        self.wfile.write(b)

    def _api(self, metod, tana):
        yol = self.path.split("?")[0]
        if yol == "/api/kitoblar" and metod == "GET":
            return self._yubor(200, json.dumps([{"id": 1, "nom": "Sarob", "narx": 45000}, {"id": 2, "nom": "Kecha va kunduz", "narx": 60000}], ensure_ascii=False))
        if yol == "/api/kitoblar" and metod == "POST":
            return self._yubor(201, json.dumps({"id": 3, **json.loads(tana or b"{}")}, ensure_ascii=False))
        if yol == "/api/aks":  # so'rovni qaytaradi
            return self._yubor(200, json.dumps({"metod": metod, "tur": (self.headers.get("Content-Type") or "").split(";")[0], "tana": tana.decode("utf8", "replace")[:200], "kalit": self.headers.get("X-Kalit"), "cookie": self.headers.get("Cookie")}, ensure_ascii=False))
        if yol.startswith("/api/ochiq"):  # boshqa manbaga ruxsat berilgan
            return self._yubor(200, json.dumps({"salom": "boshqa manba", "metod": metod}), Access_Control_Allow_Origin="*")
        if yol == "/api/fayl":  # multipart: nechta fayl va maydon kelgani
            b = tana.decode("utf8", "replace")
            return self._yubor(200, json.dumps({"tur": self.headers.get("Content-Type", "").split(";")[0], "nomlar": re.findall(r'name="([^"]+)"', b), "fayllar": re.findall(r'filename="([^"]+)"', b)}, ensure_ascii=False))
        if yol.startswith("/api/holat/"):
            return self._yubor(int(yol.rsplit("/", 1)[1]), json.dumps({"xato": "atayin"}))
        if yol == "/api/sekin":
            import time
            time.sleep(1.5)
            return self._yubor(200, '{"tayyor": true}')
        if yol == "/api/matn":
            return self._yubor(200, "salom " * 2000, "text/plain; charset=utf-8")
        if yol == "/api/oqim":
            return self._yubor(200, "data: birinchi\n\nevent: yangi\ndata: {\"id\": 7}\n\ndata: oxirgi\n\nevent: tamom\ndata: 1\n\n", "text/event-stream")
        self._yubor(404, '{"xato": "topilmadi"}')

    def _bajar(self, metod):
        n = int(self.headers.get("Content-Length") or 0)
        tana = self.rfile.read(n) if n else b""
        if self.path == "/ws":
            return self._ws()
        if self.path == "/__natija":
            NATIJA.append(tana.decode("utf8"))
            KELDI.set()
            return self._yubor(200, "")
        if self.path.startswith("/api/"):
            return self._api(metod, tana)
        yol = self.path.split("?")[0].lstrip("/") or "index.html"
        if yol in SAHIFALAR:
            turi, matn = SAHIFALAR[yol]
            return self._yubor(200, matn, turi)
        self._yubor(404, "topilmadi", "text/plain")

    def _ws(self):
        """Eng sodda WebSocket: kelgan matnni "aks: ..." qilib qaytaradi, "xayr" da yopadi."""
        import struct
        kalit = self.headers["Sec-WebSocket-Key"] + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"
        self.send_response(101)
        self.send_header("Upgrade", "websocket")
        self.send_header("Connection", "Upgrade")
        self.send_header("Sec-WebSocket-Accept", base64.b64encode(hashlib.sha1(kalit.encode()).digest()).decode())
        self.end_headers()
        self.close_connection = True
        try:
            while True:
                b = self.rfile.read(2)
                if len(b) < 2 or b[0] & 15 == 8:
                    return
                n = b[1] & 127
                if n == 126:
                    n = struct.unpack(">H", self.rfile.read(2))[0]
                niqob = self.rfile.read(4)
                matn = bytes(x ^ niqob[i % 4] for i, x in enumerate(self.rfile.read(n))).decode("utf8")
                if matn == "xayr":
                    sabab = struct.pack(">H", 1000) + "kelishildi".encode()
                    self.wfile.write(bytes([0x88, len(sabab)]) + sabab)
                    return
                j = ("aks: " + matn).encode("utf8")
                self.wfile.write(bytes([0x81, len(j)]) + j)
        except OSError:
            pass

    def do_OPTIONS(self):
        bosh = {"Access_Control_Allow_Origin": "*", "Access_Control_Allow_Methods": "PUT", "Access_Control_Allow_Headers": "X-Kalit"} if self.path.startswith("/api/ochiq-put") else {}
        self._yubor(204, "", "text/plain", **bosh)

    def do_GET(self):
        self._bajar("GET")

    def do_POST(self):
        self._bajar("POST")

    def do_PUT(self):
        self._bajar("PUT")

    def do_PATCH(self):
        self._bajar("PATCH")

    def do_DELETE(self):
        self._bajar("DELETE")


_server = None


def server_port() -> int:
    global _server
    if _server is None:
        _server = ThreadingHTTPServer(("127.0.0.1", 0), Server)
        _server.handle_error = lambda *a: None  # brauzer yopilganda uzilgan ulanishlar — odatiy
        threading.Thread(target=_server.serve_forever, daemon=True).start()
    return _server.server_address[1]


def brauzerda(code: str, files: dict, kutish: int) -> str:
    exe = next((b for b in BRAUZERLAR if os.path.exists(b)), None)
    if not exe:
        raise SystemExit("Brauzer topilmadi (Edge yoki Chrome kerak)")
    SAHIFALAR.clear()
    turlar = {".js": "text/javascript; charset=utf-8", ".mjs": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8", ".html": "text/html; charset=utf-8", ".json": "application/json", ".svg": "image/svg+xml"}
    for nom, matn in files.items():
        SAHIFALAR[nom] = (turlar.get(Path(nom).suffix, "text/plain; charset=utf-8"), matn)
    modul = ' type="module"' if re.search(r"^\s*import[\s{*'\"]", code, re.M) or re.search(r"^(?!\s)(?!.*\basync\b).*\bawait\b", code, re.M) else ""
    SAHIFALAR["index.html"] = (turlar[".html"], "<!doctype html><html><head><meta charset=\"utf-8\">" + OLDI.replace("KUTISH", str(kutish)) + "</head><body>\n" + files["index.html"] + f"\n<script{modul}>\n{code}\n</script></body></html>")
    NATIJA.clear()
    KELDI.clear()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        p = subprocess.Popen(
            [exe, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check", "--disable-extensions", "--lang=en-US", "--window-size=900,700",
             f"--user-data-dir={prof}", "--remote-debugging-port=0", f"http://127.0.0.1:{server_port()}/index.html"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            KELDI.wait(kutish / 1000 + 40)
        finally:
            if os.name == "nt":
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True)
            p.kill()
            p.wait(10)
    return NATIJA[0] if NATIJA else "\u0001BrauzerXatosi: natija olinmadi"


def nodeda(code: str, files: dict) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        for nom, matn in files.items():
            p = Path(tmp) / nom
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(matn, encoding="utf8", newline="\n")
        (Path(tmp) / "misol.mjs").write_text(code, encoding="utf8", newline="\n")
        p = subprocess.run(["node", "--no-warnings", "misol.mjs"], cwd=tmp, capture_output=True, timeout=60, env={**os.environ, "NO_COLOR": "1", "FORCE_COLOR": "0"})
    out, err = p.stdout.decode("utf8", "replace"), p.stderr.decode("utf8", "replace")
    if p.returncode:
        m = re.search(r"^(?:Uncaught )?((?:\w*Error|\w*Exception)(?: \[[A-Z_]+\])?: .*)$", err, re.M)
        out = out.rstrip("\n") + ("\n" if out else "") + "\u0001" + (m[1] if m else err.strip().splitlines()[-1])
    return out


def run_code(code, stdin=None, files=None, http=None):
    files = files or {}
    brauzer = "index.html" in files
    kutish = int(files.get("__kutish", 400))
    kalit = hashlib.sha256(json.dumps([code, files, "v3"], sort_keys=True).encode()).hexdigest()[:24]
    if kalit not in KESH:
        KESH[kalit] = brauzerda(code, files, kutish) if brauzer else nodeda(code, files)
        KESH_FAYL.write_text(json.dumps(KESH, ensure_ascii=False, indent=0), encoding="utf8")
    xom = KESH[kalit]
    qatorlar = xom.split("\n")
    err = next((q[1:] for q in qatorlar if q.startswith("\u0001")), None)
    return "\n".join(q for q in qatorlar if not q.startswith("\u0001")), err


# ---------------------------------------------------------------- JavaScript'ni ranglash
KALIT = set("async await break case catch class const continue debugger default delete do else export extends false finally for from function get if import in instanceof let new null of return set static super switch this throw true try typeof undefined var void while with yield".split())
TAYYOR = set("Array Boolean Date Error JSON Map Math Number Object Promise Proxy Reflect RegExp Set String Symbol URL URLSearchParams WeakMap alert clearInterval clearTimeout console customElements document event fetch localStorage location navigator queueMicrotask requestAnimationFrame sessionStorage setInterval setTimeout structuredClone window AbortController FormData Blob File FileReader WebSocket EventSource CustomEvent Event IntersectionObserver MutationObserver HTMLElement indexedDB crypto globalThis Intl".split())
JS_TOKEN = re.compile(r"(?P<c>//[^\n]*|/\*.*?\*/)|(?P<s>\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`)|(?P<r>(?<=[=(,:!&|?;\n{}\[ ])/(?![*/ ])(?:\\.|\[(?:\\.|[^\]\\\n])*\]|[^/\\\n])+/[dgimsuvy]*(?=[\s.,;)\]}]|$))|(?P<n>[A-Za-z_$][\w$]*)", re.S)


def highlight(code: str) -> str:
    res, pos = [], 0
    for m in JS_TOKEN.finditer(code):
        res.append(html.escape(code[pos:m.start()], quote=False))
        t = m[0]
        cls = "c" if m["c"] else "s" if m["s"] or m["r"] else "k" if t in KALIT else "t" if t in TAYYOR else None
        e = html.escape(t, quote=False)
        res.append(f'<span class="{cls}">{e}</span>' if cls else e)
        pos = m.end()
    res.append(html.escape(code[pos:], quote=False))
    return "".join(res)


_asl_render = core.render_block


def render_block(where, b):
    if b[0] != "code":
        return _asl_render(where, b)
    blk = b[1]
    f = blk.get("files") or {}
    yashirin = {k: v for k, v in f.items() if k.startswith("__")}
    chiq = _asl_render(where, b)
    for k in yashirin:  # xizmat fayllari ko'rsatilmaydi
        chiq = re.sub(r'<p class="ex-title">📄 ' + re.escape(k) + r"</p><pre[^>]*>.*?</pre>\n?", "", chiq, flags=re.S)
    chiq = re.sub(r'<p class="ex-title">📄 index\.html</p><pre class="out"></pre>\n?', "", chiq)
    if "index.html" in f and blk.get("live", True) and blk.get("run", True):
        hujjat = json.dumps({"html": f["index.html"], "js": blk["code"], "css": f.get("style.css", "")}, ensure_ascii=False)
        chiq += f'\n<div class="js-live" data-live="{html.escape(hujjat, quote=True)}"></div>'
    return chiq


core.run_code = run_code
core.highlight = highlight
core.render_block = render_block
core.MAX_SECONDS = 120


def _tartib_saqla(eski: list) -> None:
    """Eski mavzular tartibi (20.., 1.., 47..) saqlanadi, yangilari oxiriga qo'shiladi."""
    yol = core.OUT / "course.json"
    c = json.loads(yol.read_text(encoding="utf8"))
    orin = {t: i for i, t in enumerate(eski)}
    c["topics"].sort(key=lambda t: (orin.get(t["id"], 10_000 + t["id"]), t["id"]))
    yol.write_text(json.dumps(c, ensure_ascii=False, indent=1), encoding="utf8")


if __name__ == "__main__":
    core.configure("javascript", HERE, "j[0-9][0-9][0-9].py", merge=True)
    eski = [t["id"] for t in json.loads((core.OUT / "course.json").read_text(encoding="utf8"))["topics"] if t["id"] < 106]
    kod = core.main()
    if kod == 0:
        _tartib_saqla(eski)
    raise SystemExit(kod)
