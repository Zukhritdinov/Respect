import { useState } from "react";
import { Link, useOutletContext, useParams } from "react-router-dom";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "../api";
import type { CrmMe } from "./CrmLayout";
import { OnlineProgress } from "./OnlineProgress";
import { GROUP_STATUS, Msg, daysText, endTime, send, som, today, type Group, type Student } from "./ui";

type Detail = Group & { enrollments: { id: number; status: string; start_date: string; end_date: string | null; discount_percent: number; discount_amount: number; left_reason: string | null; student: { id: number; full_name: string; phone: string | null; has_account: boolean } }[] };

export default function CrmGroupDetail() {
  const { id } = useParams();
  const me = useOutletContext<CrmMe>();
  const canEnroll = me.permissions.includes("students.manage");
  const qc = useQueryClient();
  const { data: g, error } = useQuery({ queryKey: ["crm-group", id], queryFn: () => api<Detail>(`/crm/groups/${id}`) });
  const [q, setQ] = useState("");
  const { data: found } = useQuery({
    queryKey: ["crm-students-search", q], enabled: canEnroll && q.length >= 2,
    queryFn: () => api<{ items: Student[] }>(`/crm/students?q=${encodeURIComponent(q)}&limit=8`),
  });
  const [start, setStart] = useState(today());
  const [discount, setDiscount] = useState(0);
  const [msg, setMsg] = useState<{ ok: boolean; t: string } | null>(null);
  const refresh = () => { qc.invalidateQueries({ queryKey: ["crm-group", id] }); qc.invalidateQueries({ queryKey: ["crm-groups"] }); };

  if (error) return <p className="err">Guruh topilmadi yoki sizga ochiq emas.</p>;
  if (!g) return <p className="muted">Yuklanmoqda…</p>;
  const active = g.enrollments.filter((e) => e.status === "active");
  const left = g.enrollments.filter((e) => e.status !== "active");
  const inGroup = new Set(active.map((e) => e.student.id));

  async function add(s: Student) {
    setMsg(null);
    try {
      await send(`/crm/groups/${id}/members`, "POST", { student_id: s.id, start_date: start, discount_amount: discount });
      setMsg({ ok: true, t: `${s.full_name} guruhga yozildi` }); setQ(""); refresh();
    } catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }
  async function leave(eid: number, name: string) {
    const reason = (document.getElementById(`why-${eid}`) as HTMLInputElement | null)?.value || null;
    setMsg(null);
    try {
      await send(`/crm/enrollments/${eid}/leave`, "POST", { end_date: today(), reason });
      setMsg({ ok: true, t: `${name} guruhdan chiqarildi (tarixda qoladi)` }); refresh();
    } catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }

  return (
    <>
      <p className="crm-eyebrow"><Link to="/crm/guruhlar">Guruhlar</Link> · {g.course.name}</p>
      <div className="crm-head"><h1>{g.name} <span className={"pill st-" + g.status}>{GROUP_STATUS[g.status]}</span></h1><Link className="btn green" to={`/crm/guruhlar/${g.id}/davomat`}>Davomat jurnali</Link></div>
      <dl className="crm-facts">
        <div><dt>Jadval</dt><dd>{daysText(g.days)}, {g.start_time}–{endTime(g.start_time, g.duration_min)}</dd></div>
        <div><dt>O'qituvchi</dt><dd>{g.teacher.username}</dd></div>
        <div><dt>Xona</dt><dd>{g.room?.name ?? "onlayn"}</dd></div>
        <div><dt>Boshlanadi</dt><dd>{g.start_date}</dd></div>
        <div><dt>O'quvchilar</dt><dd>{g.members} / {g.capacity}</dd></div>
        <div><dt>Oylik narx</dt><dd>{som(g.course.monthly_price)}</dd></div>
      </dl>

      {canEnroll && g.members < g.capacity && ["planned", "active"].includes(g.status) && (
        <div className="crm-form wide">
          <h3>O'quvchi qo'shish</h3>
          <div className="row3">
            <label htmlFor="e-q">O'quvchini qidiring<input id="e-q" value={q} onChange={(e) => setQ(e.target.value)} placeholder="Ism yoki telefon (kamida 2 harf)" /></label>
            <label htmlFor="e-start">Qachondan<input id="e-start" type="date" value={start} onChange={(e) => setStart(e.target.value)} /></label>
            <label htmlFor="e-disc">Chegirma (so'm/oy)<input id="e-disc" type="number" min={0} step={1} value={discount} onChange={(e) => setDiscount(Number(e.target.value))} /></label>
          </div>
          {q.length >= 2 && (
            <ul className="crm-pick">
              {found?.items.filter((s) => !inGroup.has(s.id)).map((s) => (
                <li key={s.id}><span><b>{s.full_name}</b> <span className="muted small">{s.phone ?? ""}</span></span><button className="btn green small" onClick={() => add(s)}>Qo'shish</button></li>
              ))}
              {found && found.items.filter((s) => !inGroup.has(s.id)).length === 0 && <li className="muted">Topilmadi. Avval <Link to="/crm/oquvchilar">O'quvchilar</Link> sahifasida profil oching.</li>}
            </ul>
          )}
        </div>
      )}
      <Msg m={msg} />

      <h2 className="sec">A'zolar</h2>
      <div className="tablewrap">
        <table className="crm-table">
          <thead><tr><th>O'quvchi</th>{canEnroll && <th>Telefon</th>}<th>Qachondan</th><th>Chegirma</th><th>Sayt akkaunti</th>{canEnroll && <th></th>}</tr></thead>
          <tbody>
            {active.map((e) => (
              <tr key={e.id}>
                <td>{canEnroll ? <Link to={`/crm/oquvchilar/${e.student.id}`}>{e.student.full_name}</Link> : e.student.full_name}</td>
                {canEnroll && <td className="nowrap">{e.student.phone ?? "—"}</td>}
                <td>{e.start_date}</td>
                <td className="num">{e.discount_amount ? som(e.discount_amount) : e.discount_percent ? `${e.discount_percent}%` : "—"}</td>
                <td>{e.student.has_account ? "bog'langan" : <span className="muted">yo'q</span>}</td>
                {canEnroll && <td className="acts"><input id={`why-${e.id}`} className="why" placeholder="Sabab (ixtiyoriy)" /><button className="btn ghost small" onClick={() => leave(e.id, e.student.full_name)}>Chiqarish</button></td>}
              </tr>
            ))}
          </tbody>
        </table>
        {active.length === 0 && <p className="muted">Guruhda hali o'quvchi yo'q.</p>}
      </div>
      <OnlineProgress groupId={g.id} />
      {left.length > 0 && (
        <details className="crm-left"><summary>Chiqib ketganlar ({left.length})</summary>
          <ul>{left.map((e) => <li key={e.id}>{e.student.full_name} — {e.start_date} … {e.end_date}{e.left_reason ? ` (${e.left_reason})` : ""}</li>)}</ul>
        </details>
      )}
    </>
  );
}
