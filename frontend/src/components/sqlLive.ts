// PostgreSQL darsidagi misollarni o'quvchi o'zi ishga tushirishi: so'rov serverga yuboriladi va
// o'quv bazasida bajariladi va oxirida bekor qilinadi (ROLLBACK — hech narsa saqlanmaydi).
import { post } from "../api";

export type SqlResult =
  | { columns: string[]; rows: unknown[][]; truncated: boolean }
  | { status: string }
  | { error: string };

export function resultNode(r: SqlResult): HTMLElement {
  if ("error" in r) {
    return Object.assign(document.createElement("pre"), { className: "out err", textContent: "XATO: " + r.error });
  }
  if ("status" in r) {
    return Object.assign(document.createElement("p"), { className: "sql-status", textContent: r.status });
  }
  const box = Object.assign(document.createElement("div"), { className: "sqlres" });
  const t = document.createElement("table");
  const hr = t.createTHead().insertRow();
  for (const c of r.columns) hr.append(Object.assign(document.createElement("th"), { textContent: c }));
  const tb = t.createTBody();
  for (const row of r.rows) {
    const tr = tb.insertRow();
    for (const v of row) {
      const td = tr.insertCell();
      if (v === null) td.append(Object.assign(document.createElement("i"), { className: "null", textContent: "NULL" }));
      else td.textContent = String(v);
    }
  }
  box.append(t, Object.assign(document.createElement("p"), { className: "muted small", textContent: `${r.rows.length}${r.truncated ? "+" : ""} qator` }));
  return box;
}

export async function runSql(sql: string): Promise<SqlResult[]> {
  return (await post<{ results: SqlResult[] }>("/sql/run", { sql })).results;
}

export function initSqlLive(root: ParentNode = document) {
  for (const el of root.querySelectorAll<HTMLElement>(".sql-live[data-sql]")) {
    const asl = el.dataset.sql!;
    el.replaceChildren();
    const yurit = Object.assign(document.createElement("button"), { type: "button", className: "btn green", textContent: "▶ Ishga tushirish" });
    const tahrir = Object.assign(document.createElement("button"), { type: "button", className: "btn ghost-d", textContent: "✏️ Kodni o'zgartirish" });
    const qayt = Object.assign(document.createElement("button"), { type: "button", className: "btn ghost-d", textContent: "↺ Asl holi", hidden: true });
    const kod = Object.assign(document.createElement("textarea"), { value: asl, spellcheck: false, hidden: true, rows: Math.min(16, asl.split("\n").length + 2) });
    kod.setAttribute("aria-label", "SQL so'rov");
    const natija = Object.assign(document.createElement("div"), { className: "sql-out" });
    const ishga = async () => {
      yurit.disabled = true;
      natija.replaceChildren(Object.assign(document.createElement("p"), { className: "muted small", textContent: "Bajarilmoqda…" }));
      try {
        const res = await runSql(kod.value);
        natija.replaceChildren(...res.map(resultNode));
      } catch (e) {
        natija.replaceChildren(resultNode({ error: (e as Error).message }));
      } finally {
        yurit.disabled = false;
      }
    };
    yurit.onclick = ishga;
    tahrir.onclick = () => { kod.hidden = !kod.hidden; qayt.hidden = kod.hidden; if (!kod.hidden) kod.focus(); };
    qayt.onclick = () => { kod.value = asl; };
    kod.onkeydown = (e) => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); ishga(); } };
    el.append(yurit, tahrir, qayt, kod, natija);
  }
}
