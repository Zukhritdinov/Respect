import { useEffect, useMemo, useState } from "react";
import { Link, useOutletContext, useParams } from "react-router-dom";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "../api";
import type { CrmMe } from "./CrmLayout";
import { DAYS, Msg, send, uzDate, uzMonth } from "./ui";

type Cell = { status: string; grade?: number | null; comment?: string | null };
type Journal = {
  group: { id: number; name: string }; month: string; today: string;
  days: { date: string; scheduled: boolean; status: string; topic: string | null }[];
  students: { student_id: number; full_name: string; counts: Record<string, number>; percent: number | null; cells: Record<string, Cell> }[];
};
type Lesson = {
  group: { id: number; name: string; start_time: string; duration_min: number }; date: string; scheduled: boolean;
  session: { id: number; status: string; topic: string | null; note: string | null } | null;
  students: { student_id: number; full_name: string; status: string | null; grade: number | null; comment: string | null }[];
};

export const ST: Record<string, { t: string; s: string }> = {
  present: { t: "Keldi", s: "✓" }, late: { t: "Kechikdi", s: "K" }, absent: { t: "Kelmadi", s: "✕" }, excused: { t: "Sababli", s: "S" },
};
const shift = (m: string, d: number) => { const [y, mo] = m.split("-").map(Number); const x = new Date(y, mo - 1 + d, 1); return `${x.getFullYear()}-${String(x.getMonth() + 1).padStart(2, "0")}`; };
const wd = (iso: string) => DAYS[(new Date(iso + "T00:00:00").getDay() + 6) % 7];

export default function CrmJournal() {
  const { id } = useParams();
  const me = useOutletContext<CrmMe>();
  const canMark = me.permissions.includes("attendance.mark");
  const qc = useQueryClient();
  const [month, setMonth] = useState<string | null>(null);
  const { data: j } = useQuery({ queryKey: ["crm-journal", id, month], queryFn: () => api<Journal>(`/crm/groups/${id}/journal${month ? `?month=${month}` : ""}`) });
  // belgilanadigan kun: bugun dars bo'lsa — bugun, aks holda oxirgi o'tgan dars kuni
  const defaultDay = useMemo(() => j ? ([...j.days].reverse().find((d) => d.date <= j.today && d.status !== "empty")?.date ?? null) : null, [j]);
  const [day, setDay] = useState<string | null>(null);
  useEffect(() => { if (!day && defaultDay) setDay(defaultDay); }, [defaultDay, day]);
  const { data: lesson } = useQuery({ queryKey: ["crm-lesson", id, day], enabled: !!day, queryFn: () => api<Lesson>(`/crm/groups/${id}/lesson/${day}`) });

  type Row = { student_id: number; status: string | null; grade: number | null; comment: string };
  const [rows, setRows] = useState<Row[]>([]);
  const [topic, setTopic] = useState("");
  const [cancelled, setCancelled] = useState(false);
  const [msg, setMsg] = useState<{ ok: boolean; t: string } | null>(null);
  useEffect(() => {
    if (!lesson) return;
    setRows(lesson.students.map((s) => ({ student_id: s.student_id, status: s.status, grade: s.grade, comment: s.comment ?? "" })));
    setTopic(lesson.session?.topic ?? "");
    setCancelled(lesson.session?.status === "cancelled");
  }, [lesson]);
  useEffect(() => setMsg(null), [day]);
  const upd = (sid: number, p: Partial<Row>) => setRows((r) => r.map((x) => (x.student_id === sid ? { ...x, ...p } : x)));

  async function save() {
    if (!day || !lesson) return;
    const missing = rows.filter((r) => !r.status).length;
    if (!cancelled && missing) { setMsg({ ok: false, t: `${missing} ta o'quvchi belgilanmagan` }); return; }
    try {
      await send(`/crm/groups/${id}/lesson/${day}`, "PUT", {
        status: cancelled ? "cancelled" : "held", topic: topic || null, extra: !lesson.scheduled,
        marks: cancelled ? [] : rows.map((r) => ({ student_id: r.student_id, status: r.status, grade: r.status === "absent" || r.status === "excused" ? null : r.grade, comment: r.comment || null })),
      });
      setMsg({ ok: true, t: cancelled ? "Dars bekor qilindi deb belgilandi" : "Davomat saqlandi" });
      qc.invalidateQueries({ queryKey: ["crm-journal", id] }); qc.invalidateQueries({ queryKey: ["crm-lesson", id, day] }); qc.invalidateQueries({ queryKey: ["crm-today"] });
    } catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }

  if (!j) return <p className="muted">Yuklanmoqda…</p>;
  const editable = canMark && !!day && day <= j.today;

  return (
    <>
      <p className="crm-eyebrow"><Link to="/crm/davomat">Davomat</Link> · <Link to={`/crm/guruhlar/${id}`}>{j.group.name}</Link></p>
      <h1>{j.group.name}: davomat</h1>

      {day && lesson && (
        <section className="crm-form wide">
          <div className="crm-head">
            <h3>{uzDate(day)} darsi{!lesson.scheduled && " (qo'shimcha)"}</h3>
            <label htmlFor="j-day" className="inline">Kun: <input id="j-day" type="date" max={j.today} value={day} onChange={(e) => setDay(e.target.value)} /></label>
          </div>
          {editable ? (
            <>
              <div className="row2">
                <label htmlFor="j-topic">Dars mavzusi<input id="j-topic" maxLength={200} value={topic} onChange={(e) => setTopic(e.target.value)} placeholder="Masalan: ro'yxatlar va sikllar" disabled={cancelled} /></label>
                <label className="inline"><input type="checkbox" checked={cancelled} onChange={(e) => setCancelled(e.target.checked)} /> Dars bo'lmadi (bekor qilindi)</label>
              </div>
              {!cancelled && (
                <>
                  <div className="row-btns"><button type="button" className="btn ghost small" onClick={() => setRows((r) => r.map((x) => ({ ...x, status: x.status ?? "present" })))}>Belgilanmaganlarni «Keldi» qilish</button></div>
                  <div className="tablewrap">
                    <table className="crm-table att">
                      <thead><tr><th>O'quvchi</th><th>Holati</th><th>Baho</th><th>Izoh</th></tr></thead>
                      <tbody>
                        {lesson.students.map((s) => {
                          const r = rows.find((x) => x.student_id === s.student_id);
                          if (!r) return null;
                          const noGrade = r.status === "absent" || r.status === "excused";
                          return (
                            <tr key={s.student_id}>
                              <td>{s.full_name}</td>
                              <td><div className="seg" role="radiogroup" aria-label={`${s.full_name} holati`}>
                                {Object.entries(ST).map(([k, v]) => (
                                  <button key={k} type="button" role="radio" aria-checked={r.status === k} className={"st-" + k + (r.status === k ? " on" : "")} onClick={() => upd(s.student_id, { status: k })}>{v.t}</button>
                                ))}
                              </div></td>
                              <td><select aria-label="Baho" value={r.grade ?? ""} disabled={noGrade} onChange={(e) => upd(s.student_id, { grade: e.target.value ? Number(e.target.value) : null })}>
                                <option value="">—</option>{[5, 4, 3, 2].map((g) => <option key={g} value={g}>{g}</option>)}</select></td>
                              <td><input className="why" aria-label="Izoh" maxLength={200} value={r.comment} onChange={(e) => upd(s.student_id, { comment: e.target.value })} /></td>
                            </tr>
                          );
                        })}
                      </tbody>
                    </table>
                    {lesson.students.length === 0 && <p className="muted">Bu kuni guruhda o'quvchi bo'lmagan.</p>}
                  </div>
                </>
              )}
              <div className="row-btns"><button className="btn green" onClick={save}>Saqlash</button></div>
              <Msg m={msg} />
            </>
          ) : (
            <p className="muted">{lesson.session ? (lesson.session.status === "cancelled" ? "Dars bekor qilingan." : `Mavzu: ${lesson.session.topic ?? "—"}`) : "Bu dars hali belgilanmagan."}</p>
          )}
        </section>
      )}

      <div className="crm-head">
        <h2 className="sec">Oylik jurnal</h2>
        <div className="row-btns">
          <button className="btn ghost small" onClick={() => setMonth(shift(j.month, -1))}>← Oldingi oy</button>
          <b className="month">{uzMonth(j.month)}</b>
          <button className="btn ghost small" onClick={() => setMonth(shift(j.month, 1))}>Keyingi oy →</button>
        </div>
      </div>
      <div className="tablewrap">
        <table className="journal">
          <thead>
            <tr>
              <th className="name">O'quvchi</th>
              {j.days.map((d) => (
                <th key={d.date} className={"d " + d.status + (d.date === day ? " sel" : "")} title={d.topic ?? undefined}>
                  <button type="button" disabled={d.status === "future"} onClick={() => setDay(d.date)}><span>{Number(d.date.slice(8))}</span><small>{wd(d.date)}</small></button>
                </th>
              ))}
              <th>%</th>
            </tr>
          </thead>
          <tbody>
            {j.students.map((s) => (
              <tr key={s.student_id}>
                <td className="name">{s.full_name}</td>
                {j.days.map((d) => {
                  const c = s.cells[d.date];
                  return <td key={d.date} className={"c " + (c ? "st-" + c.status : "")} title={c?.comment ?? undefined}>
                    {c && c.status !== "out" ? <>{ST[c.status].s}{c.grade ? <sup>{c.grade}</sup> : null}</> : null}
                  </td>;
                })}
                <td className="num">{s.percent === null ? "—" : `${s.percent}%`}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {j.days.length === 0 && <p className="muted">Bu oyda dars kuni yo'q.</p>}
      </div>
      <p className="muted small legend">✓ keldi · K kechikdi · ✕ kelmadi · S sababli · kichik raqam — baho. Ustun sarlavhasini bosib, o'sha kunni ochasiz.</p>
    </>
  );
}
