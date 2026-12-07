import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { api } from "../api";
import { Msg, send, uzDate } from "./ui";

export type Lead = {
  id: number; full_name: string; phone: string; course: string | null; source: "site" | "manual"; status: string;
  reject_reason: string | null; student_id: number | null; created_at: string; updated_at: string;
  notes?: { id: number; text: string; created_at: string; author: string | null }[];
};
export const LEAD_STATUS: Record<string, string> = { new: "Yangi", contacted: "Bog'lanildi", student: "O'quvchi bo'ldi", rejected: "Rad etdi" };
/** Server vaqtni UTC'da beradi (ba'zan zonasiz) — foydalanuvchining mahalliy vaqtiga o'tkazamiz */
export function leadTime(iso: string) {
  const d = new Date(/[zZ]|[+-]\d\d:\d\d$/.test(iso) ? iso : iso + "Z");
  const p = (n: number) => String(n).padStart(2, "0");
  const local = `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`;
  return `${uzDate(local, false)}, ${p(d.getHours())}:${p(d.getMinutes())}`;
}

export default function CrmLeads() {
  const nav = useNavigate();
  const [status, setStatus] = useState("new");
  const [q, setQ] = useState("");
  const { data: sum } = useQuery({ queryKey: ["crm-leads-summary"], queryFn: () => api<Record<string, number>>("/crm/leads/summary") });
  const { data } = useQuery({
    queryKey: ["crm-leads", status, q],
    queryFn: () => api<{ total: number; items: Lead[] }>(`/crm/leads?status=${status}&q=${encodeURIComponent(q)}`),
  });
  const [open, setOpen] = useState(false);
  const [f, setF] = useState({ full_name: "", phone: "", course: "" });
  const [msg, setMsg] = useState<{ ok: boolean; t: string } | null>(null);

  async function create(e: React.FormEvent) {
    e.preventDefault();
    setMsg(null);
    try {
      const x = await send<Lead>("/crm/leads", "POST", { ...f, course: f.course.trim() || null });
      nav(`/crm/arizalar/${x.id}`);
    } catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }

  return (
    <>
      <p className="crm-eyebrow">O'quv jarayoni</p>
      <div className="crm-head"><h1>Arizalar</h1><button className="btn green" onClick={() => setOpen(!open)}>{open ? "Yopish" : "Qo'lda qo'shish"}</button></div>
      {open && (
        <form className="crm-form wide" onSubmit={create}>
          <div className="row3">
            <label htmlFor="l-name">Ism<input id="l-name" required minLength={2} value={f.full_name} onChange={(e) => setF({ ...f, full_name: e.target.value })} placeholder="Sardor Karimov" /></label>
            <label htmlFor="l-phone">Telefon<input id="l-phone" type="tel" required value={f.phone} onChange={(e) => setF({ ...f, phone: e.target.value })} placeholder="+998 90 123 45 67" /></label>
            <label htmlFor="l-course">Qiziqqan kursi<input id="l-course" value={f.course} onChange={(e) => setF({ ...f, course: e.target.value })} placeholder="Python" /></label>
          </div>
          <p className="muted small">Qo'ng'iroq qilgan yoki markazga o'zi kelgan odam uchun.</p>
          <button className="btn green">Ariza ochish</button>
          <Msg m={msg} />
        </form>
      )}
      <div className="jstabs" role="tablist" aria-label="Ariza holati">
        {Object.entries(LEAD_STATUS).map(([k, v]) => (
          <button key={k} role="tab" aria-selected={status === k} onClick={() => setStatus(k)}>{v}<small>{sum?.[k] ?? ""}</small></button>
        ))}
      </div>
      <div className="crm-filters">
        <input className="search" id="l-q" placeholder="Ism yoki telefon bo'yicha qidirish" value={q} onChange={(e) => setQ(e.target.value)} />
      </div>
      <div className="tablewrap">
        <table className="crm-table">
          <thead><tr><th>Ism</th><th>Telefon</th><th>Kurs</th><th>Qayerdan</th><th>Tushgan vaqti</th></tr></thead>
          <tbody>
            {data?.items.map((x) => (
              <tr key={x.id}>
                <td><Link to={`/crm/arizalar/${x.id}`}><b>{x.full_name}</b></Link>{x.reject_reason && <div className="muted small">{x.reject_reason}</div>}</td>
                <td className="nowrap">{x.phone}</td>
                <td>{x.course ?? <span className="muted">—</span>}</td>
                <td>{x.source === "site" ? "Sayt" : "Qo'lda"}</td>
                <td className="nowrap">{leadTime(x.created_at)}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {data?.items.length === 0 && <p className="muted">{q ? "Hech narsa topilmadi." : status === "new" ? "Yangi ariza yo'q." : "Bu holatda ariza yo'q."}</p>}
        {data && <p className="muted small">Jami: {data.total}</p>}
      </div>
    </>
  );
}
