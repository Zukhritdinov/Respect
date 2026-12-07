// Darsdagi JS misollarini o'quvchi o'z brauzerida ishga tushirishi: kod alohida (sandbox) iframe ichida bajariladi.
// allow-same-origin YO'Q — kod saytning cookie, localStorage va API'siga yeta olmaydi.
const OLDI = `<script>(()=>{const f=(v,ich)=>typeof v==='string'?(ich?JSON.stringify(v):v):typeof v==='function'?'[Function: '+(v.name||'anonim')+']':v instanceof Error?v.name+': '+v.message:v instanceof Element?'<'+v.tagName.toLowerCase()+(v.id?'#'+v.id:'')+'>':Array.isArray(v)?'['+v.map(x=>f(x,1)).join(', ')+']':v&&typeof v==='object'&&(Object.getPrototypeOf(v)===Object.prototype||Object.getPrototypeOf(v)===null)?'{'+Object.entries(v).map(([k,x])=>k+': '+f(x,1)).join(', ')+'}':v instanceof Map?'Map('+v.size+')':v instanceof Set?'Set('+v.size+')':String(v);
const y=(t,xato)=>parent.postMessage({jsLive:1,t,xato},'*');
for(const n of ['log','warn','error','info'])console[n]=(...a)=>y(a.map(x=>f(x)).join(' '));
window.alert=m=>y('[alert] '+m);window.confirm=m=>{y('[confirm] '+m);return true};window.prompt=(m,d)=>{y('[prompt] '+m);return d??''};
addEventListener('error',e=>y(e.error?e.error.name+': '+e.error.message:e.message,1));
addEventListener('unhandledrejection',e=>{const r=e.reason;y(r instanceof Error?r.name+': '+r.message:'Promise: '+r,1)})})()<\/script>`;

const xavfsiz = (js: string) => js.replace(/<\/script/gi, "<\\/script");

const toliq = (html: string) => /<!DOCTYPE|<html/i.test(html);

function hujjat(d: { html: string; js: string; css: string }) {
  if (toliq(d.html)) {
    // Misol to'liq sahifa bo'lsa: konsol ushlagichini <head> boshiga qo'yamiz, sahifaning o'zi o'zgarmaydi
    const doc = d.html.replace(/<head[^>]*>/i, (m) => m + OLDI);
    return doc === d.html ? OLDI + doc : doc;
  }
  const modul = /^\s*import[\s{*'"]/m.test(d.js) || /^(?!\s)(?!.*\basync\b).*\bawait\b/m.test(d.js);
  return `<!doctype html><html><head><meta charset="utf-8">${OLDI}<style>body{font:15px system-ui;margin:10px}${d.css}</style></head><body>${d.html}<script${modul ? ' type="module"' : ""}>${xavfsiz(d.js)}<\/script></body></html>`;
}

export function initJsLive(root: ParentNode = document) {
  const tozalash: (() => void)[] = [];
  for (const el of root.querySelectorAll<HTMLElement>(".js-live[data-live]")) {
    const d = JSON.parse(el.dataset.live!) as { html: string; js: string; css: string };
    el.replaceChildren();
    const yurit = Object.assign(document.createElement("button"), { type: "button", className: "btn green", textContent: "▶ Ishga tushirish" });
    const tahrir = Object.assign(document.createElement("button"), { type: "button", className: "btn ghost-d", textContent: "✏️ Kodni o'zgartirish" });
    // Tahrirlanadigan qism: odatda JS; misol to'liq HTML sahifa yoki faqat HTML bo'lsa — HTML
    const maydon: "js" | "html" = toliq(d.html) || !d.js.trim() ? "html" : "js";
    const kod = Object.assign(document.createElement("textarea"), { value: d[maydon], spellcheck: false, hidden: true, rows: Math.min(24, d[maydon].split("\n").length + 1) });
    kod.setAttribute("aria-label", maydon === "js" ? "JavaScript kodi" : "HTML kodi");
    const oyna = document.createElement("iframe");
    oyna.setAttribute("sandbox", "allow-scripts allow-forms");
    oyna.title = "Misol natijasi";
    oyna.hidden = true;
    const konsol = document.createElement("pre");
    konsol.className = "out";
    konsol.hidden = true;
    yurit.onclick = () => {
      konsol.textContent = "";
      konsol.hidden = oyna.hidden = false;
      void oyna.offsetWidth; // avval joylashsin: aks holda ichkarida o'lchamlar 0 bo'ladi
      oyna.srcdoc = hujjat({ ...d, [maydon]: kod.value });
    };
    tahrir.onclick = () => { kod.hidden = !kod.hidden; if (!kod.hidden) kod.focus(); };
    const tingla = (e: MessageEvent) => {
      if (e.source !== oyna.contentWindow || !e.data?.jsLive || konsol.childElementCount > 500) return;
      const q = document.createElement("div");
      q.textContent = String(e.data.t);
      if (e.data.xato) q.className = "err";
      konsol.append(q);
    };
    window.addEventListener("message", tingla);
    tozalash.push(() => window.removeEventListener("message", tingla));
    el.append(yurit, tahrir, kod, oyna, konsol);
  }
  return () => tozalash.forEach((f) => f());
}
