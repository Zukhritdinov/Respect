import { useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "../api";
import { Msg, send } from "./ui";
import { LEAD_STATUS, leadTime, type Lead } from "./CrmLeads";

export default function CrmLeadDetail() {
  const { id } = useParams();
  const nav = useNavigate();
  const qc = useQueryClient();
  const { data: x, error } = useQuery({ queryKey: ["crm-lead", id], queryFn: () => api<Lead>(`/crm/leads/${id}`) });
  const [note, setNote] = useState("");
  const [reason, setReason] = useState("");
  const [rejecting, setRejecting] = useState(false);
  const [msg, setMsg] = useState<{ ok: boolean; t: string } | null>(null);

  function fresh(l: Lead) {
    qc.setQueryData(["crm-lead", id], l);
    qc.invalidateQueries({ queryKey: ["crm-leads"] });
    qc.invalidateQueries({ queryKey: ["crm-leads-summary"] });
  }
  async function act(fn: () => Promise<void>) {
    setMsg(null);
    try { await fn(); } catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }
  const setStatus = (status: string, reject_reason?: string) =>
    act(async () => { fresh(await send<Lead>(`/crm/leads/${id}`, "PATCH", { status, reject_reason })); setRejecting(false); setReason(""); });
  const addNote = (e: React.FormEvent) => {
    e.preventDefault();
    act(async () => { fresh(await send<Lead>(`/crm/leads/${id}/notes`, "POST", { text: note })); setNote(""); });
  };
  const convert = () =>
    act(async () => {
      if (!confirm(`${x?.full_name} uchun o'quvchi profili ochilsinmi?`)) return;
      const r = await send<{ lead: Lead; student_id: number }>(`/crm/leads/${id}/convert`, "POST", {});
      fresh(r.lead);
      qc.invalidateQueries({ queryKey: ["crm-students"] });
      nav(`/crm/oquvchilar/${r.student_id}`);
    });

  if (error) return <p className="err">{(error as Error).message}</p>;
  if (!x) return <p className="muted">Yuklanmoqda…</p>;
  const closed = x.status === "student";
  return (
    <>
      <p className="crm-eyebrow"><Link to="/crm/arizalar">Arizalar</Link></p>
      <div className="crm-head"><h1>{x.full_name}</h1><span className={`pill ld-${x.status}`}>{LEAD_STATUS[x.status]}</span></div>
      <dl className="crm-facts">
        <div><dt>Telefon</dt><dd><a href={`tel:${x.phone.replace(/[^\d+]/g, "")}`}>{x.phone}</a></dd></div>
        <div><dt>Qiziqqan kursi</dt><dd>{x.course ?? "—"}</dd></div>
        <div><dt>Qayerdan</dt><dd>{x.source === "site" ? "Sayt formasi" : "Qo'lda kiritilgan"}</dd></div>
        <div><dt>Tushgan vaqti</dt><dd>{leadTime(x.created_at)}</dd></div>
        {x.reject_reason && <div><dt>Rad etish sababi</dt><dd>{x.reject_reason}</dd></div>}
      </dl>

      {closed ? (
        <p>Bu ariza o'quvchiga aylantirilgan: <Link to={`/crm/oquvchilar/${x.student_id}`}><b>o'quvchi profili</b></Link>.</p>
      ) : (
        <div className="lead-actions">
          {x.status !== "contacted" && <button className="btn ghost" onClick={() => setStatus("contacted")}>Bog'lanildi</button>}
          {x.status !== "new" && <button className="btn ghost" onClick={() => setStatus("new")}>Yangiga qaytarish</button>}
          {x.status !== "rejected" && <button className="btn ghost" onClick={() => setRejecting(!rejecting)}>Rad etdi…</button>}
          <button className="btn green" onClick={convert}>O'quvchiga aylantirish</button>
        </div>
      )}
      {rejecting && (
        <form className="crm-form" onSubmit={(e) => { e.preventDefault(); setStatus("rejected", reason); }}>
          <label htmlFor="ld-reason">Nega rad etdi?<input id="ld-reason" required maxLength={200} value={reason} onChange={(e) => setReason(e.target.value)} placeholder="Masalan: narx qimmat, vaqti to'g'ri kelmadi" /></label>
          <button className="btn green">Saqlash</button>
        </form>
      )}
      <Msg m={msg} />

      <h2 className="sec">Izohlar</h2>
      <form className="crm-form" onSubmit={addNote}>
        <label htmlFor="ld-note">Yangi izoh<textarea id="ld-note" required maxLength={500} rows={2} value={note} onChange={(e) => setNote(e.target.value)} placeholder="Masalan: dushanba kuni qayta qo'ng'iroq qilish" /></label>
        <button className="btn green">Izoh qo'shish</button>
      </form>
      <ul className="lead-notes">
        {x.notes?.map((n) => (
          <li key={n.id}><span className="muted small">{leadTime(n.created_at)} · {n.author ?? "sayt"}</span><p>{n.text}</p></li>
        ))}
        {x.notes?.length === 0 && <li className="muted">Hali izoh yo'q.</li>}
      </ul>
    </>
  );
}
