// HTML va CSS kurslari: jonli misol / mashq / amaliyot bloklari (".css-live[data-live]", tools/css_course/build_css.py yasaydi).
// Kod o'quvchining brauzerida, alohida (sandbox) iframe ichida chiziladi — allow-same-origin YO'Q.
// Tekshiruv ekrandan tashqaridagi, eni QAT'IY 700px bo'lgan yashirin iframe'da bajariladi (asl kursdagi KURS_TEST bilan bir xil
// sharoit) — shuning uchun natija telefon yoki kompyuter ekraniga bog'liq emas. Javob postMessage bilan qaytadi.
// Tekshiruv qatori: [selektor, xossa, kutilgan].
//   CSS xossasi: kutilgan qiymat brauzerning o'zi orqali hisoblangan ko'rinishga keltiriladi (red -> rgb(255, 0, 0)).
//   HTML uchun maxsus "xossalar": @soni (elementlar soni; ">=3" ham bo'ladi), @matn (matni), @attr:nom (atribut qiymati;
//   yo'q bo'lsa "yo'q"), @bor (element bormi: "ha" / "yo'q").
//   Qiymat oldidagi belgi: "=" — aynan shu matn, "~" — shu matn ichida, "!" — bunday BO'LMASIN.
// O'quvchi kodi shu brauzerda (localStorage) saqlanadi; "↺ Asl holi" uni o'chiradi.

type Check = [string, string, string];
type Lang = "css" | "html";
type Data = { html: string; css: string; h?: number; first?: Lang; steps?: Check[][]; practice?: boolean; sol?: { html: string; css: string } };
type Row = { sel: string; prop: string; expected: string; actual: string; ok: boolean };

const BASE = 'body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;margin:16px;line-height:1.5;color:#1e293b;background:#fff}';
const TEKSHIRUV_ENI = 700;

const TEKSHIRUVCHI = `<script>(()=>{const P=/(::(?:before|after|marker|placeholder|first-line|first-letter|selection))$/;
const sol=s=>String(s).replace(/[ \\t\\n\\r\\f]+/g,' ').replace(/^ | $/g,''); /* NBSP (&nbsp;) saqlanadi */
function solish(row,actual,expected){if(expected.startsWith('='))return{...row,actual,ok:actual===sol(expected.slice(1))};
if(expected.startsWith('~'))return{...row,actual,ok:actual.includes(sol(expected.slice(1)))};
if(expected.startsWith('!'))return{...row,actual,ok:actual!==sol(expected.slice(1))};return{...row,actual,ok:actual===sol(expected)}}
function maxsus(sel,prop,expected){const row={sel,prop,expected};let all=[];try{all=[...document.querySelectorAll(sel)]}catch(e){return{...row,ok:false,actual:"noto'g'ri selektor"}}
if(prop==='@soni'){const n=all.length,m=expected.match(/^(>=|<=|=)?\\s*(\\d+)$/);if(!m)return{...row,ok:false,actual:String(n)};const k=+m[2];
return{...row,actual:String(n),ok:m[1]==='>='?n>=k:m[1]==='<='?n<=k:n===k}}
if(prop==='@bor')return solish(row,all.length?'ha':"yo'q",expected);
const el=all[0];if(!el)return{...row,ok:false,actual:'element topilmadi'};
if(prop==='@matn')return solish(row,sol(el.textContent),expected);
if(prop.startsWith('@attr:')){const v=el.getAttribute(prop.slice(6));return solish(row,v===null?"yo'q":sol(v),expected)}
return{...row,ok:false,actual:"noma'lum tekshiruv"}}
function run(checks){return checks.map(([sel,prop,expected])=>{if(prop.startsWith('@'))return maxsus(sel,prop,expected);
let t=sel,ps=null;const pm=sel.match(P);if(pm){ps=pm[1];t=sel.slice(0,-pm[1].length)}
let el=null;try{el=document.querySelector(t)}catch(e){}const row={sel,prop,expected};if(!el)return{...row,ok:false,actual:'element topilmadi'};
const actual=getComputedStyle(el,ps).getPropertyValue(prop).trim();
if(expected.startsWith('='))return{...row,actual,ok:actual===expected.slice(1).trim()};
if(expected.startsWith('~'))return{...row,actual,ok:actual.includes(expected.slice(1).trim())};
const neg=expected.startsWith('!'),value=neg?expected.slice(1).trim():expected;
const sp=/^(HTML|BODY|HEAD)$/.test(el.tagName),par=sp?document.documentElement:(el.parentNode||document.body),pr=sp?document.createElement('div'):el.cloneNode(true);
pr.style.setProperty(prop,value);par.appendChild(pr);const want=getComputedStyle(pr).getPropertyValue(prop).trim();pr.remove();
return{...row,actual,ok:neg?actual!==want:actual===want}})}
addEventListener('message',e=>{if(e.source===parent&&e.data&&e.data.cssCheck)parent.postMessage({cssRows:e.data.cssCheck.map(run),id:e.data.id},'*')})})()<\/script>`;

const xavfsiz = (s: string) => s.replace(/<\/(script|style)/gi, "<\\/$1");

function hujjat(html: string, css: string, tekshir = false) {
  return `<!doctype html><html lang="uz"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">`
    + `<style>${BASE}</style><style>${xavfsiz(css)}</style>${tekshir ? TEKSHIRUVCHI : ""}</head><body>${html}</body></html>`;
}

const el = <K extends keyof HTMLElementTagNameMap>(tag: K, props: Partial<HTMLElementTagNameMap[K]> = {}) =>
  Object.assign(document.createElement(tag), props);

const NOMLAR: Record<string, string> = { "@soni": "soni", "@matn": "matni", "@bor": "bormi" };
function yozuv(r: Row) {
  const v = r.expected.replace(/^[=~]/, "");
  if (!r.prop.startsWith("@")) return `${r.sel} { ${r.prop}: ${v} }`;
  const nom = r.prop.startsWith("@attr:") ? `${r.prop.slice(6)} atributi` : NOMLAR[r.prop] ?? r.prop;
  return `${r.sel} — ${nom}: ${r.expected.startsWith("~") ? "…" + v + "…" : v}`;
}

function natija(rows: Row[]) {
  const ul = el("ul", { className: "check-list" });
  for (const r of rows) {
    const li = el("li", { className: r.ok ? "good" : "err" });
    li.append((r.ok ? "✅ " : "❌ ") + yozuv(r));
    if (!r.ok) li.append(el("small", { textContent: ` — hozir: ${r.actual || "(bo'sh)"}` }));
    ul.append(li);
  }
  return ul;
}

// Tekshiruv: yashirin, eni qat'iy iframe'da kodni chizib, javobni kutadi
let sorovSoni = 0;
function tekshirish(html: string, css: string, steps: Check[][]): Promise<Row[][] | null> {
  return new Promise((done) => {
    const f = el("iframe", { title: "Tekshiruv", tabIndex: -1 });
    f.setAttribute("sandbox", "allow-scripts");
    f.setAttribute("aria-hidden", "true");
    f.style.cssText = `position:fixed;left:-10000px;top:0;width:${TEKSHIRUV_ENI}px;height:400px;border:0`;
    const id = ++sorovSoni;
    const tugat = (r: Row[][] | null) => { window.removeEventListener("message", tingla); clearTimeout(vaqt); f.remove(); done(r); };
    const tingla = (e: MessageEvent) => {
      if (e.source === f.contentWindow && e.data?.id === id && Array.isArray(e.data.cssRows)) tugat(e.data.cssRows as Row[][]);
    };
    const vaqt = window.setTimeout(() => tugat(null), 10000);
    window.addEventListener("message", tingla);
    f.onload = () => f.contentWindow?.postMessage({ cssCheck: steps, id }, "*");
    document.body.append(f);
    f.srcdoc = hujjat(html, css, true);
  });
}

function saqlangan(kalit: string): { html: string; css: string } | null {
  try {
    const v = JSON.parse(localStorage.getItem(kalit) || "null");
    return v && typeof v.html === "string" && typeof v.css === "string" ? v : null;
  } catch { return null; }
}

export function initCssLive(root: ParentNode = document) {
  const tozalash: (() => void)[] = [];
  root.querySelectorAll<HTMLElement>(".css-live[data-live]").forEach((box, tartib) => {
    const d = JSON.parse(box.dataset.live!) as Data;
    const steps = d.steps ?? [];
    const tekshir = steps.some((s) => s.length);
    const birinchi: Lang = d.first ?? "css";
    const kalit = `rs-live:${location.pathname}:${tartib}`;
    box.replaceChildren();

    const kod = saqlangan(kalit) ?? { css: d.css, html: d.html };
    const saqla = () => {
      try {
        if (kod.css === d.css && kod.html === d.html) localStorage.removeItem(kalit);
        else localStorage.setItem(kalit, JSON.stringify(kod));
      } catch { /* xotira to'la yoki taqiqlangan — jim */ }
    };
    let faol: Lang = birinchi;
    const tablar = el("div", { className: "cl-tabs" });
    const tugma = (k: Lang) => el("button", { type: "button", textContent: k.toUpperCase() });
    const tCss = tugma("css"), tHtml = tugma("html");
    const asl = el("button", { type: "button", className: "cl-reset", textContent: "↺ Asl holi", title: "Kodni asl holiga qaytarish" });
    if (birinchi === "html") tablar.append(tHtml, tCss, asl); else tablar.append(tCss, tHtml, asl);
    const maydon = document.createElement("textarea");
    maydon.spellcheck = false;
    maydon.setAttribute("autocapitalize", "off");
    const qatorlar = () => { maydon.rows = Math.min(18, Math.max(4, maydon.value.split("\n").length + 1)); };
    const oyna = el("iframe", { title: "Natija" });
    oyna.setAttribute("sandbox", "allow-scripts");
    oyna.style.height = `${d.h ?? 170}px`;

    let kechik = 0;
    const chiz = () => {
      window.clearTimeout(kechik);
      kechik = 0;
      oyna.srcdoc = hujjat(kod.html, kod.css);
    };
    const almash = (k: Lang) => {
      faol = k;
      maydon.value = kod[k];
      maydon.setAttribute("aria-label", k.toUpperCase() + " kodi");
      tCss.className = k === "css" ? "on" : "";
      tHtml.className = k === "html" ? "on" : "";
      qatorlar();
    };
    almash(birinchi);
    tCss.onclick = () => almash("css");
    tHtml.onclick = () => almash("html");
    maydon.oninput = () => {
      kod[faol] = maydon.value;
      qatorlar();
      saqla();
      window.clearTimeout(kechik);
      kechik = window.setTimeout(chiz, 300);
    };
    maydon.onkeydown = (e) => { // Tab — 2 ta bo'shliq (fokus muharrirdan chiqib ketmasin)
      if (e.key !== "Tab" || e.shiftKey) return;
      e.preventDefault();
      maydon.setRangeText("  ", maydon.selectionStart, maydon.selectionEnd, "end");
      maydon.dispatchEvent(new Event("input"));
    };
    box.append(tablar, maydon, oyna);

    const javob = el("div", { className: "cl-result" });
    asl.onclick = () => {
      kod.css = d.css; kod.html = d.html; saqla(); almash(faol); chiz();
      javob.replaceChildren();
      box.closest(".task")?.querySelectorAll("ol.steps > li").forEach((li) => { li.className = ""; });
    };

    if (tekshir || d.sol) {
      const amallar = el("div", { className: "cl-actions" });
      const yechim = el("div", { className: "cl-sol", hidden: true });
      if (tekshir) {
        const tb = el("button", { type: "button", className: "btn green", textContent: "Tekshirish" });
        tb.onclick = async () => {
          tb.disabled = true;
          const rows = await tekshirish(kod.html, kod.css, steps);
          tb.disabled = false;
          javob.replaceChildren();
          if (!rows) { javob.append(el("p", { className: "err", textContent: "Tekshirib bo'lmadi — qayta urinib ko'ring." })); return; }
          const lis = box.closest(".task")?.querySelectorAll<HTMLElement>("ol.steps > li") ?? [];
          let bajarildi = 0, jami = 0;
          rows.forEach((r, k) => {
            if (!r.length) return; // bu qadam natijaga qarab o'zi tekshiriladi
            jami++;
            const ok = r.every((x) => x.ok);
            if (ok) bajarildi++;
            if (lis[k]) lis[k].className = ok ? "ok" : "bad";
            if (d.practice) {
              if (!ok) javob.append(el("p", { className: "err", textContent: `${k + 1}-qadam:` }), natija(r.filter((x) => !x.ok)));
            } else javob.append(natija(r));
          });
          const hammasi = bajarildi === jami;
          javob.prepend(el("p", {
            className: hammasi ? "good" : "err",
            textContent: hammasi ? "🎉 Barakalla! Hammasi to'g'ri." : d.practice ? `${bajarildi} / ${jami} qadam bajarildi` : "Hali hammasi emas — qizil qatorlarga qarang.",
          }));
        };
        amallar.append(tb);
      }
      if (d.sol) {
        const sol = d.sol;
        const sb = el("button", { type: "button", className: "btn ghost-d", textContent: "💡 Yechimni ko'rish" });
        sb.onclick = () => {
          yechim.hidden = !yechim.hidden;
          sb.textContent = yechim.hidden ? "💡 Yechimni ko'rish" : "Yechimni yashirish";
        };
        const qoy = el("button", { type: "button", className: "btn ghost-d", textContent: "Yechimni muharrirga qo'yish" });
        qoy.onclick = () => { kod.css = sol.css; kod.html = sol.html; saqla(); almash(birinchi); chiz(); };
        const qism = (k: Lang) => (sol[k] !== d[k] || (k === birinchi && sol[k].trim()))
          && yechim.append(el("p", { className: `code-label b-${k}`, textContent: k.toUpperCase() }), el("pre", { className: `code-${k}`, textContent: sol[k] }));
        if (birinchi === "html") { qism("html"); qism("css"); } else { qism("css"); qism("html"); }
        yechim.append(qoy);
        amallar.append(sb);
      }
      box.append(amallar, javob, yechim);
    }
    void oyna.offsetWidth; // avval joylashsin: aks holda ichkarida o'lchamlar 0 bo'ladi
    chiz();
  });
  return () => tozalash.forEach((f) => f());
}
