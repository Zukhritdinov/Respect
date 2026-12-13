// Aiogram kursi: Python mashqlarini o'quvchi brauzerida AVTOMATIK tekshirish (".py-live[data-live]").
// Pyodide (brauzerdagi CPython) + soxta aiogram (aiogram_stub.py) ishlatiladi — Telegram'ga ulanmaydi.
// Oqim: stub exec -> o'quvchi kodi exec -> tekshiruvchi (feed/feed_callback bilan soxta xabar yuboradi) -> ✅/❌.
import STUB from "./aiogram_stub.py?raw";

const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v0.27.2/full/";

type Data = { start: string; sol?: string; check: string; shart?: string };

let _py: Promise<any> | null = null;

function yuklaPyodide(holat: (s: string) => void): Promise<any> {
  if (_py) return _py;
  _py = (async () => {
    holat("Python dvigateli yuklanmoqda… (birinchi marta ~10 soniya)");
    if (!(window as any).loadPyodide) {
      await new Promise<void>((res, rej) => {
        const s = document.createElement("script");
        s.src = PYODIDE + "pyodide.js";
        s.onload = () => res();
        s.onerror = () => rej(new Error("Pyodide skriptini yuklab bo'lmadi"));
        document.head.appendChild(s);
      });
    }
    const py = await (window as any).loadPyodide({ indexURL: PYODIDE });
    // soxta aiogram'ni o'rnatamiz (sys.modules ga aiogram.* qo'shiladi)
    await py.runPythonAsync(STUB);
    return py;
  })();
  return _py;
}

// O'quvchi kodi + tekshiruvchини bajaruvchi Python runner. LEARNER va CHECK globallardan olinadi.
const RUNNER = `
import json, io, sys, traceback
import aiogram_test as _at
_at.reset()
_T = []
def ok(cond, msg):
    _T.append({"ok": bool(cond), "msg": msg})

_out = io.StringIO()
_ns = {"__name__": "lesson"}
_result = {"teks": _T, "out": "", "crash": None}
_old = sys.stdout
sys.stdout = _out
try:
    try:
        exec(LEARNER, _ns)
    except Exception as e:
        _result["crash"] = "Kodingizda xato: " + "".join(traceback.format_exception_only(type(e), e)).strip()
    else:
        _src = "async def _chk(feed, feed_callback, ok, ns, at, F, src):\\n"
        for _line in CHECK.split("\\n"):
            _src += "    " + _line + "\\n"
        _g = {}
        exec(_src, _g)
        try:
            await _g["_chk"](_at.feed, _at.feed_callback, ok, _ns, _at, _at.F, LEARNER)
        except AssertionError as e:
            _T.append({"ok": False, "msg": str(e) or "Tekshiruv o'tmadi"})
        except Exception as e:
            _result["crash"] = "Tekshiruvda xato: " + "".join(traceback.format_exception_only(type(e), e)).strip()
finally:
    sys.stdout = _old
_result["out"] = _out.getvalue()
json.dumps(_result)
`;

export function initPyLive(root: ParentNode = document) {
  const bloklar = [...root.querySelectorAll<HTMLElement>(".py-live[data-live]")];
  bloklar.forEach((el, i) => {
    const d = JSON.parse(el.dataset.live!) as Data;
    el.replaceChildren();
    const kalit = `rs-pylive:${location.pathname}:${i}`;
    const saqlangan = (() => { try { return localStorage.getItem(kalit); } catch { return null; } })();

    const kod = Object.assign(document.createElement("textarea"), {
      value: saqlangan ?? d.start,
      spellcheck: false,
      rows: Math.min(26, (saqlangan ?? d.start).split("\n").length + 1),
    });
    kod.setAttribute("aria-label", "Python kodi");
    kod.oninput = () => { try { localStorage.setItem(kalit, kod.value); } catch { /* */ } };

    const amallar = document.createElement("div");
    amallar.className = "pl-actions";
    const yurit = Object.assign(document.createElement("button"), { type: "button", className: "btn green", textContent: "▶ Tekshirish" });
    const yech = Object.assign(document.createElement("button"), { type: "button", className: "btn ghost-d", textContent: "💡 Yechim" });
    const asl = Object.assign(document.createElement("button"), { type: "button", className: "btn ghost-d", textContent: "↺ Asl holi" });
    amallar.append(yurit, d.sol ? yech : "", asl);

    const natija = document.createElement("div");
    natija.className = "pl-result";

    asl.onclick = () => {
      kod.value = d.start;
      kod.rows = Math.min(26, d.start.split("\n").length + 1);
      try { localStorage.removeItem(kalit); } catch { /* */ }
      natija.replaceChildren();
    };
    if (d.sol) {
      let ochiq = false;
      yech.onclick = () => {
        ochiq = !ochiq;
        if (ochiq) { kod.value = d.sol!; kod.rows = Math.min(26, d.sol!.split("\n").length + 1); yech.textContent = "↩ Mening kodim"; }
        else { kod.value = saqlangan ?? d.start; yech.textContent = "💡 Yechim"; }
      };
    }

    yurit.onclick = async () => {
      yurit.disabled = true;
      natija.replaceChildren(Object.assign(document.createElement("p"), { className: "pl-info", textContent: "⏳ Ishga tushmoqda…" }));
      const holat = (s: string) => { const p = natija.querySelector(".pl-info"); if (p) p.textContent = "⏳ " + s; };
      try {
        const py = await yuklaPyodide(holat);
        py.globals.set("LEARNER", kod.value);
        py.globals.set("CHECK", d.check);
        const javob = JSON.parse(await py.runPythonAsync(RUNNER));
        korsat(natija, javob);
      } catch (e: any) {
        natija.replaceChildren(Object.assign(document.createElement("p"), { className: "pl-err", textContent: "Xato: " + (e?.message || e) }));
      } finally {
        yurit.disabled = false;
      }
    };

    if (d.shart) {
      const sh = document.createElement("div");
      sh.className = "pl-shart";
      sh.innerHTML = d.shart;
      el.append(sh);
    }
    el.append(kod, amallar, natija);
  });
  return () => {};
}

function korsat(natija: HTMLElement, javob: { teks: { ok: boolean; msg: string }[]; out: string; crash: string | null }) {
  natija.replaceChildren();
  if (javob.crash) {
    natija.append(Object.assign(document.createElement("p"), { className: "pl-err", textContent: "❌ " + javob.crash }));
  }
  const ul = document.createElement("ul");
  ul.className = "pl-checks";
  for (const t of javob.teks) {
    const li = document.createElement("li");
    li.className = t.ok ? "pl-ok" : "pl-no";
    li.textContent = (t.ok ? "✅ " : "❌ ") + t.msg;
    ul.append(li);
  }
  if (javob.teks.length) natija.append(ul);
  const hammasi = javob.teks.length > 0 && javob.teks.every((t) => t.ok) && !javob.crash;
  if (hammasi) natija.append(Object.assign(document.createElement("p"), { className: "pl-done", textContent: "🎉 Barakalla! Hamma tekshiruv o'tdi." }));
  if (javob.out.trim()) {
    const pre = document.createElement("pre");
    pre.className = "pl-out";
    pre.textContent = javob.out.trimEnd();
    natija.append(pre);
  }
}
