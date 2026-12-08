import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import { Msg, send, type Student } from "./ui";
import { Donut, StatCard } from "./charts";

type Stats = { active: number; archived: number; with_account: number; no_group: number; new_this_month: number };

export default function CrmStudents() {
  const nav = useNavigate();
  const [q, setQ] = useState("");
  const [status, setStatus] = useState("active");
  const { data } = useQuery({ queryKey: ["crm-students", q, status], queryFn: () => api<{ total: number; items: Student[] }>(`/crm/students?q=${encodeURIComponent(q)}&status=${status}`) });
  const { data: stats } = useQuery({ queryKey: ["crm-students-stats"], queryFn: () => api<Stats>("/crm/students/stats") });
  const [open, setOpen] = useState(false);
  const [f, setF] = useState({ full_name: "", phone: "", parent_name: "", parent_phone: "", birth_date: "" });
  const [msg, setMsg] = useState<{ ok: boolean; t: string } | null>(null);

  async function create(e: React.FormEvent) {
    e.preventDefault();
    setMsg(null);
    const body = Object.fromEntries(Object.entries(f).map(([k, v]) => [k, v.trim() || null]));
    try {
      const s = await send<Student>("/crm/students", "POST", body);
      nav(`/crm/oquvchilar/${s.id}`);
    } catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }

  return (
    <>
      <p className="crm-eyebrow">O'quv jarayoni</p>
      <div className="crm-head"><h1>O'quvchilar</h1><button className="btn green" onClick={() => setOpen(!open)}>{open ? "Yopish" : "Yangi o'quvchi"}</button></div>
      {open && (
        <form className="crm-form wide" onSubmit={create}>
          <div className="row3">
            <label htmlFor="s-name">Ism va familiya<input id="s-name" required minLength={3} value={f.full_name} onChange={(e) => setF({ ...f, full_name: e.target.value })} placeholder="Sardor Karimov" /></label>
            <label htmlFor="s-phone">Telefon<input id="s-phone" type="tel" value={f.phone} onChange={(e) => setF({ ...f, phone: e.target.value })} placeholder="+998 90 123 45 67" /></label>
            <label htmlFor="s-birth">Tug'ilgan sana<input id="s-birth" type="date" value={f.birth_date} onChange={(e) => setF({ ...f, birth_date: e.target.value })} /></label>
          </div>
          <div className="row3">
            <label htmlFor="s-pname">Ota-onasi<input id="s-pname" value={f.parent_name} onChange={(e) => setF({ ...f, parent_name: e.target.value })} /></label>
            <label htmlFor="s-pphone">Ota-onasining telefoni<input id="s-pphone" type="tel" value={f.parent_phone} onChange={(e) => setF({ ...f, parent_phone: e.target.value })} /></label>
          </div>
          <p className="muted small">Sayt akkaunti keyingi sahifada bog'lanadi (o'quvchi saytda o'zi ro'yxatdan o'tgan bo'lsa).</p>
          <button className="btn green">Profil ochish</button>
          <Msg m={msg} />
        </form>
      )}
      {stats && stats.active + stats.archived > 0 && (
        <>
          <div className="kpi-row">
            <StatCard tone="green" label="Faol o'quvchilar" value={stats.active}
              hint={stats.new_this_month ? `+${stats.new_this_month} shu oy` : undefined} />
            <StatCard tone="plain" label="Akkaunt bog'langan" value={stats.with_account}
              hint={stats.active ? `${Math.round((100 * stats.with_account) / stats.active)}%` : undefined} />
            <StatCard tone="coral" label="Guruhsiz o'quvchilar" value={stats.no_group}
              hint={stats.no_group ? "biriktirish kerak" : "hammasi guruhda"} />
            <StatCard tone="yellow" label="Arxivda" value={stats.archived} />
          </div>
          {stats.active > 0 && (
            <div className="chart-grid">
              <div className="chart-card">
                <h3>Guruhga biriktirilganlik</h3>
                <p className="cc-sub">Faol o'quvchilar</p>
                <Donut center={String(stats.active)} sub="faol" slices={[
                  { label: "Guruhda", value: stats.active - stats.no_group, color: "var(--green)" },
                  { label: "Guruhsiz", value: stats.no_group, color: "var(--coral)" },
                ]} />
              </div>
              <div className="chart-card">
                <h3>Sayt akkaunti</h3>
                <p className="cc-sub">Faol o'quvchilar</p>
                <Donut center={`${Math.round((100 * stats.with_account) / stats.active)}%`} sub="bog'langan" slices={[
                  { label: "Akkaunt bor", value: stats.with_account, color: "var(--green)" },
                  { label: "Yo'q", value: stats.active - stats.with_account, color: "var(--line-strong)" },
                ]} />
              </div>
            </div>
          )}
        </>
      )}
      <div className="crm-filters">
        <input className="search" id="s-q" placeholder="Ism yoki telefon bo'yicha qidirish" value={q} onChange={(e) => setQ(e.target.value)} />
        <select id="s-status" value={status} onChange={(e) => setStatus(e.target.value)} aria-label="Holat"><option value="active">Faol</option><option value="archived">Arxiv</option></select>
      </div>
      <div className="tablewrap">
        <table className="crm-table">
          <thead><tr><th>O'quvchi</th><th>Telefon</th><th>Ota-onasi</th><th>Guruhlar</th><th>Sayt akkaunti</th></tr></thead>
          <tbody>
            {data?.items.map((s) => (
              <tr key={s.id}>
                <td><Link to={`/crm/oquvchilar/${s.id}`}><b>{s.full_name}</b></Link></td>
                <td className="nowrap">{s.phone ?? "—"}</td>
                <td>{s.parent_name ?? "—"}{s.parent_phone && <div className="muted small">{s.parent_phone}</div>}</td>
                <td className="num">{s.active_groups}</td>
                <td>{s.account ? s.account.username : <span className="muted">bog'lanmagan</span>}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {data?.items.length === 0 && <p className="muted">{q ? "Hech kim topilmadi." : "Hali o'quvchi yo'q. «Yangi o'quvchi» tugmasi bilan qo'shing."}</p>}
        {data && <p className="muted small">Jami: {data.total}</p>}
      </div>
    </>
  );
}
