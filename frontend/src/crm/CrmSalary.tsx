import { useState } from "react";
import { useOutletContext } from "react-router-dom";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "../api";
import type { CrmMe } from "./CrmLayout";
import { Msg, send, som, today, uzMonth } from "./ui";

type Row = { teacher: { id: number; username: string }; percent: number; revenue: number; salary: number;
  payout: { amount: number; paid_at: string; note: string | null } | null };
type All = { month: string; items: Row[]; total_revenue: number; total_salary: number; total_paid: number };
type GroupLine = { group: { id: number; name: string }; revenue: number };
type My = { month: string; percent: number; revenue: number; salary: number; groups: GroupLine[]; payout: Row["payout"] };

const thisMonth = () => today().slice(0, 7);

export default function CrmSalary() {
  const me = useOutletContext<CrmMe>();
  const canAll = me.permissions.includes("salary.view_all");
  const canPay = me.permissions.includes("salary.pay");
  const [month, setMonth] = useState(thisMonth());
  return (
    <>
      <p className="crm-eyebrow">Moliya</p>
      <h1>Maosh <span className="muted">· {uzMonth(month)}</span></h1>
      <p className="muted small">Maosh = o'qituvchi guruhlariga tushgan to'lovning foizi. O'quvchi to'lamasa — tushmaydi.
        To'lovlar eng eski qarzdan boshlab oylarga taqsimlanadi.</p>
      <div className="crm-filters">
        <label htmlFor="s-month" className="inline">Oy <input id="s-month" type="month" max={thisMonth()} value={month} onChange={(e) => setMonth(e.target.value || thisMonth())} /></label>
      </div>
      {canAll ? <AllTeachers month={month} canPay={canPay} /> : <MySalary month={month} />}
    </>
  );
}

function AllTeachers({ month, canPay }: { month: string; canPay: boolean }) {
  const qc = useQueryClient();
  const { data } = useQuery({ queryKey: ["crm-salary", month], queryFn: () => api<All>(`/crm/salary?month=${month}`) });
  const [msg, setMsg] = useState<{ ok: boolean; t: string } | null>(null);
  const refresh = () => qc.invalidateQueries({ queryKey: ["crm-salary"] });

  async function setRate(id: number, name: string, current: number) {
    const v = window.prompt(`${name} — tushumdan necha foiz? (0–100)`, String(current));
    if (v === null) return;
    const percent = Number(v);
    if (!Number.isInteger(percent) || percent < 0 || percent > 100) { setMsg({ ok: false, t: "Foiz 0–100 oralig'ida butun son bo'lsin" }); return; }
    try { await send(`/crm/teachers/${id}/salary-rate`, "PUT", { percent }); setMsg({ ok: true, t: `${name}: foiz ${percent}% qilindi` }); refresh(); }
    catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }
  async function markPaid(r: Row) {
    if (r.salary <= 0) { setMsg({ ok: false, t: "Maosh 0 — to'lovga hojat yo'q" }); return; }
    if (!window.confirm(`${r.teacher.username}ga ${uzMonth(month)} uchun ${som(r.salary)} berildi deb belgilansinmi?`)) return;
    try { await send("/crm/salary/payout", "POST", { teacher_id: r.teacher.id, month, amount: r.salary, paid_at: today() }); setMsg({ ok: true, t: `${r.teacher.username}: ${som(r.salary)} to'langan deb belgilandi` }); refresh(); }
    catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }

  return (
    <>
      {data && <dl className="crm-facts">
        <div><dt>Jami tushum</dt><dd>{som(data.total_revenue)}</dd></div>
        <div><dt>Jami maosh</dt><dd>{som(data.total_salary)}</dd></div>
        <div><dt>To'langan</dt><dd className={data.total_paid >= data.total_salary ? "good" : ""}>{som(data.total_paid)}</dd></div>
      </dl>}
      <Msg m={msg} />
      <div className="tablewrap">
        <table className="crm-table">
          <thead><tr><th>O'qituvchi</th><th className="num">Foiz</th><th className="num">Tushum</th><th className="num">Maosh</th><th>Holat</th>{canPay && <th></th>}</tr></thead>
          <tbody>
            {data?.items.map((r) => (
              <tr key={r.teacher.id}>
                <td><b>{r.teacher.username}</b></td>
                <td className="num">{canPay ? <button className="btn ghost small" onClick={() => setRate(r.teacher.id, r.teacher.username, r.percent)}>{r.percent}%</button> : `${r.percent}%`}</td>
                <td className="num">{som(r.revenue)}</td>
                <td className="num"><b>{som(r.salary)}</b></td>
                <td>{r.payout ? <span className="good small">To'langan · {som(r.payout.amount)}</span> : <span className="muted small">to'lanmagan</span>}</td>
                {canPay && <td>{!r.payout && r.salary > 0 && <button className="btn green small" onClick={() => markPaid(r)}>To'landi</button>}</td>}
              </tr>
            ))}
          </tbody>
        </table>
        {data?.items.length === 0 && <p className="muted">O'qituvchi yo'q.</p>}
      </div>
    </>
  );
}

function MySalary({ month }: { month: string }) {
  const { data } = useQuery({ queryKey: ["crm-salary-my", month], queryFn: () => api<My>(`/crm/salary/my?month=${month}`) });
  if (!data) return null;
  return (
    <>
      <dl className="crm-facts">
        <div><dt>Tushum</dt><dd>{som(data.revenue)}</dd></div>
        <div><dt>Foiz</dt><dd>{data.percent}%</dd></div>
        <div><dt>Maosh</dt><dd><b>{som(data.salary)}</b></dd></div>
        <div><dt>Holat</dt><dd className={data.payout ? "good" : "muted"}>{data.payout ? "To'langan" : "to'lanmagan"}</dd></div>
      </dl>
      <h2 className="sec">Guruhlar bo'yicha</h2>
      {data.groups.length === 0 ? <p className="muted">Bu oyda tushum bo'lmagan.</p> : (
        <div className="tablewrap">
          <table className="crm-table">
            <thead><tr><th>Guruh</th><th className="num">Tushum</th></tr></thead>
            <tbody>{data.groups.map((g) => <tr key={g.group.id}><td>{g.group.name}</td><td className="num">{som(g.revenue)}</td></tr>)}</tbody>
          </table>
        </div>
      )}
      {data.percent === 0 && <p className="muted small">Maosh foizi hali belgilanmagan — direktorga murojaat qiling.</p>}
    </>
  );
}
