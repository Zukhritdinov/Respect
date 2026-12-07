// Eski (HTML kursdan olingan) simulyatorlar skripti — faqat kerak bo'lganda yuklanadi.
declare global { interface Window { RS_LEGACY?: { init(id: string): boolean } } }

let loading: Promise<void> | null = null;
export function loadLegacy(): Promise<void> {
  if (window.RS_LEGACY) return Promise.resolve();
  loading ??= new Promise((res, rej) => {
    const s = document.createElement("script");
    s.src = "/legacy.js";
    s.onload = () => res();
    s.onerror = () => { loading = null; rej(new Error("legacy.js yuklanmadi")); };
    document.head.appendChild(s);
  });
  return loading;
}

export async function initSimulators(lessonId: string) {
  try {
    await loadLegacy();
    // Qayta yozilgan darslarda simulyatorlar eski dars raqami bilan belgilangan (data-sim)
    const sims = [...document.querySelectorAll<HTMLElement>(".lesson [data-sim]")].map((e) => e.dataset.sim!);
    for (const id of sims.length ? sims : [lessonId]) window.RS_LEGACY?.init(id);
  } catch (e) { console.error(e); }
}

// JavaScript kursi runtime'i (nazariya muharrirlari va mashqlar)
declare global { interface Window { RS_JS?: { mount(id: number, view: "theory" | "ex"): boolean } } }
let jsLoading: Promise<void> | null = null;
export function loadJsRuntime(): Promise<void> {
  if (window.RS_JS) return Promise.resolve();
  jsLoading ??= new Promise((res, rej) => {
    const s = document.createElement("script");
    s.src = "/js-runtime.js";
    s.onload = () => res();
    s.onerror = () => { jsLoading = null; rej(new Error("js-runtime.js yuklanmadi")); };
    document.head.appendChild(s);
  });
  return jsLoading;
}
