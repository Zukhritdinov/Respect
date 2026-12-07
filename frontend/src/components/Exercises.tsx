import { useState } from "react";
import { post } from "../api";
import type { SqlResult } from "./sqlLive";

type Fb = { correct: boolean; hint?: string; result?: SqlResult | null };

function SqlTable({ r }: { r: SqlResult }) {
  if ("error" in r) return <pre className="out err">XATO: {r.error}</pre>;
  if ("status" in r) return null;
  return (
    <div className="sqlres">
      <table>
        <thead><tr>{r.columns.map((c, i) => <th key={i}>{c}</th>)}</tr></thead>
        <tbody>{r.rows.map((row, i) => (
          <tr key={i}>{row.map((v, k) => <td key={k}>{v === null ? <i className="null">NULL</i> : String(v)}</td>)}</tr>
        ))}</tbody>
      </table>
      <p className="muted small">{r.rows.length}{r.truncated ? "+" : ""} qator</p>
    </div>
  );
}

export default function Exercises({ slug, lessonId, items, kinds }: { slug: string; lessonId: string; items: string[]; kinds?: string[] }) {
  const [vals, setVals] = useState<string[]>(() => items.map(() => ""));
  const [fb, setFb] = useState<(Fb | null)[]>(() => items.map(() => null));

  async function check(i: number) {
    try {
      const r = await post<Fb>(`/courses/${slug}/lessons/${lessonId}/exercise`, { index: i, answer: vals[i] });
      setFb((old) => old.map((f, k) => (k === i ? r : f)));
    } catch { /* tarmoq xatosi: jim */ }
  }
  if (!items.length) return null;
  const set = (i: number, v: string) => setVals((old) => old.map((x, k) => (k === i ? v : x)));
  return (
    <section className="block">
      <h2>✍️ Mashqlar</h2>
      {items.map((q, i) => {
        const sql = kinds?.[i] === "sql";
        const f = fb[i];
        return (
          <div className="ex" key={i}>
            <p><b>{i + 1}.</b> <span dangerouslySetInnerHTML={{ __html: q }} /></p>
            {sql ? (
              <div className="ex-sql">
                <textarea value={vals[i]} placeholder="SELECT …" spellCheck={false} rows={4} aria-label="SQL so'rovingiz"
                  onChange={(e) => set(i, e.target.value)}
                  onKeyDown={(e) => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); check(i); } }} />
                <button className="btn green" onClick={() => check(i)}>Tekshirish</button>
                <span className="muted small">yoki Ctrl + Enter</span>
              </div>
            ) : (
              <div className="ex-row">
                <input value={vals[i]} placeholder="Javobingiz" spellCheck={false}
                  onChange={(e) => set(i, e.target.value)}
                  onKeyDown={(e) => e.key === "Enter" && check(i)} />
                <button className="btn green" onClick={() => check(i)}>Tekshirish</button>
              </div>
            )}
            {f && <p className={f.correct ? "good" : "err"}>{f.correct ? "✅ To'g'ri!" : "❌ " + (f.hint ?? "Noto'g'ri, qayta urinib ko'ring")}</p>}
            {f?.result && <SqlTable r={f.result} />}
          </div>
        );
      })}
    </section>
  );
}
