import { useEffect, useState } from "react";
import { Link, useOutletContext, useParams } from "react-router-dom";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "../api";
import type { CrmMe } from "./CrmLayout";
import { BalanceBadge, BillingTable, PaymentsList, type Balance } from "./finance";
import { Msg, daysText, send, som, type Student } from "./ui";

function DiscountEdit({ eid, value, onSaved }: { eid: number; value: number; onSaved: () => void }) {
  const [v, setV] = useState(String(value));
  const [m, setM] = useState<{ ok: boolean; t: string } | null>(null);
  async function save() {
    try { await send(`/crm/enrollments/${eid}/discount`, "POST", { discount_amount: Number(v) || 0 }); setM({ ok: true, t: "Saqlandi" }); onSaved(); }
    catch (err) { setM({ ok: false, t: (err as Error).message }); }
  }
  return (
    <span className="disc-edit">
      <label htmlFor={`disc-${eid}`} className="small muted">Chegirma, so'm/oy</label>
      <input id={`disc-${eid}`} type="number" min={0} step={1} value={v} onChange={(e) => setV(e.target.value)} />
      <button className="btn ghost small" disabled={Number(v) === value} onClick={save}>Saqlash</button>
      {m && <span className={m.ok ? "good small" : "err small"}>{m.t}</span>}
    </span>
  );
}

type Acc = { id: number; username: string; email: string };

// Menejer: ota-ona akkauntini farzandga biriktiradi/ajratadi. Ota-ona kabinetida farzandining ma'lumotini ko'radi.
function ParentsBox({ studentId }: { studentId: string }) {
  const qc = useQueryClient();
  const { data: parents } = useQuery({ queryKey: ["crm-parents", studentId], queryFn: () => api<Acc[]>(`/crm/students/${studentId}/parents`) });
  const [q, setQ] = useState("");
  const [m, setM] = useState<{ ok: boolean; t: string } | null>(null);
  const { data: users } = useQuery({ queryKey: ["crm-parent-pick", q], enabled: q.length >= 2, queryFn: () => api<Acc[]>(`/crm/site-users?q=${encodeURIComponent(q)}`) });
  const refresh = () => qc.invalidateQueries({ queryKey: ["crm-parents", studentId] });
  const linkedIds = new Set(parents?.map((p) => p.id));

  async function link(login: string, name: string) {
    try { await send(`/crm/students/${studentId}/parents`, "POST", { login }); setM({ ok: true, t: `${name} biriktirildi` }); setQ(""); refresh(); }
    catch (err) { setM({ ok: false, t: (err as Error).message }); }
  }
  async function unlink(pid: number, name: string) {
    if (!window.confirm(`${name}ni farzanddan ajratamizmi?`)) return;
    try { await api(`/crm/students/${studentId}/parents/${pid}`, { method: "DELETE" }); setM({ ok: true, t: `${name} ajratildi` }); refresh(); }
    catch (err) { setM({ ok: false, t: (err as Error).message }); }
  }

  return (
    <div className="crm-form">
      <h3>Ota-onalar</h3>
      {parents && parents.length > 0 ? (
        <ul className="crm-pick">
          {parents.map((p) => (
            <li key={p.id}><span><b>{p.username}</b> <span className="muted small">{p.email}</span></span>
              <button className="btn ghost small" onClick={() => unlink(p.id, p.username)}>Ajratish</button></li>
          ))}
        </ul>
      ) : <p className="muted small">Hali ota-ona biriktirilmagan.</p>}
      <p className="muted small">Ota-ona saytda ro'yxatdan o'tgan bo'lsa, akkauntini topib biriktiring. U kabinetida farzandining davomati, bahosi va qarzini ko'radi.</p>
      <label htmlFor="sd-par">Login yoki email<input id="sd-par" value={q} onChange={(e) => setQ(e.target.value)} placeholder="kamida 2 harf" /></label>
      {q.length >= 2 && (
        <ul className="crm-pick">
          {users?.filter((u) => !linkedIds.has(u.id)).map((u) => (
            <li key={u.id}><span><b>{u.username}</b> <span className="muted small">{u.email}</span></span>
              <button className="btn green small" onClick={() => link(u.username, u.username)}>Biriktirish</button></li>
          ))}
          {users?.filter((u) => !linkedIds.has(u.id)).length === 0 && <li className="muted">Bunday akkaunt topilmadi.</li>}
        </ul>
      )}
      <Msg m={m} />
    </div>
  );
}

type Form = { full_name: string; phone: string; birth_date: string; parent_name: string; parent_phone: string; note: string; status: string };
const toForm = (s: Student): Form => ({ full_name: s.full_name, phone: s.phone ?? "", birth_date: s.birth_date ?? "", parent_name: s.parent_name ?? "", parent_phone: s.parent_phone ?? "", note: s.note ?? "", status: s.status });

export default function CrmStudentDetail() {
  const { id } = useParams();
  const qc = useQueryClient();
  const me = useOutletContext<CrmMe>();
  const canPay = me.permissions.includes("payments.accept");
  const canManage = me.permissions.includes("students.manage");
  const seeMoney = canPay || me.permissions.includes("debts.view");
  const { data: s, error } = useQuery({ queryKey: ["crm-student", id], queryFn: () => api<Student>(`/crm/students/${id}`) });
  const { data: bal } = useQuery({ queryKey: ["crm-balance", Number(id)], enabled: seeMoney, queryFn: () => api<Balance>(`/crm/students/${id}/balance`) });
  const [f, setF] = useState<Form | null>(null);
  const [msg, setMsg] = useState<{ ok: boolean; t: string } | null>(null);
  const [q, setQ] = useState("");
  const { data: users } = useQuery({ queryKey: ["crm-site-users", q], enabled: q.length >= 2, queryFn: () => api<{ id: number; username: string; email: string }[]>(`/crm/site-users?q=${encodeURIComponent(q)}`) });
  useEffect(() => { if (s) setF(toForm(s)); }, [s]);

  if (error) return <p className="err">O'quvchi topilmadi.</p>;
  if (!s || !f) return <p className="muted">Yuklanmoqda…</p>;

  async function save(userId: number | null, note?: string) {
    setMsg(null);
    const body = { ...Object.fromEntries(Object.entries(f!).map(([k, v]) => [k, (v as string).trim() || null])), status: f!.status, user_id: userId };
    try {
      await send(`/crm/students/${id}`, "PATCH", body);
      setMsg({ ok: true, t: note ?? "Saqlandi" }); setQ("");
      qc.invalidateQueries({ queryKey: ["crm-student", id] }); qc.invalidateQueries({ queryKey: ["crm-students"] });
    } catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }
  const field = (k: keyof Form, label: string, type = "text") => (
    <label htmlFor={`sd-${k}`}>{label}<input id={`sd-${k}`} type={type} value={f[k]} onChange={(e) => setF({ ...f, [k]: e.target.value })} /></label>
  );

  // Arxivlash/tiklash — boshqa maydonlarni o'zgartirmaslik uchun joriy ma'lumotni to'liq yuboramiz.
  async function toggleArchive() {
    const arch = s!.status !== "archived";
    if (arch && !window.confirm(`${s!.full_name}ni arxivga o'tkazamizmi? Ro'yxatdan yo'qoladi, lekin tarixi saqlanadi.`)) return;
    setMsg(null);
    try {
      await send(`/crm/students/${id}`, "PATCH", {
        full_name: s!.full_name, phone: s!.phone, birth_date: s!.birth_date, parent_name: s!.parent_name,
        parent_phone: s!.parent_phone, note: s!.note, user_id: s!.account?.id ?? null, status: arch ? "archived" : "active",
      });
      setMsg({ ok: true, t: arch ? "Arxivlandi" : "Tiklandi" });
      qc.invalidateQueries({ queryKey: ["crm-student", id] }); qc.invalidateQueries({ queryKey: ["crm-students"] });
    } catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }

  return (
    <>
      <p className="crm-eyebrow"><Link to="/crm/oquvchilar">O'quvchilar</Link></p>
      <div className="crm-head">
        <h1>{s.full_name}</h1>
        <span className="row-btns">
          {s.status === "archived" && <span className="pill soon">Arxiv</span>}
          {canManage && <button className="btn ghost small" onClick={toggleArchive}>{s.status === "archived" ? "Tiklash" : "Arxivlash"}</button>}
        </span>
      </div>
      <div className="crm-two">
        <form className="crm-form" onSubmit={(e) => { e.preventDefault(); save(s.account?.id ?? null); }}>
          <h3>Ma'lumotlar</h3>
          {field("full_name", "Ism va familiya")}
          <div className="row2">{field("phone", "Telefon", "tel")}{field("birth_date", "Tug'ilgan sana", "date")}</div>
          <div className="row2">{field("parent_name", "Ota-onasi")}{field("parent_phone", "Ota-onasining telefoni", "tel")}</div>
          <label htmlFor="sd-note">Izoh<textarea id="sd-note" rows={2} maxLength={500} value={f.note} onChange={(e) => setF({ ...f, note: e.target.value })} /></label>
          <label className="inline"><input type="checkbox" checked={f.status === "archived"} onChange={(e) => setF({ ...f, status: e.target.checked ? "archived" : "active" })} /> Arxivga o'tkazish (o'qishni tugatgan)</label>
          <button className="btn green">Saqlash</button>
          <Msg m={msg} />
        </form>
        <div>
          <div className="crm-form">
            <h3>Sayt akkaunti</h3>
            {s.account ? (
              <>
                <p>Bog'langan: <b>{s.account.username}</b>. O'quvchi saytga kirganda kabinetida o'z guruhlarini ko'radi.</p>
                <button className="btn ghost small" onClick={() => save(null, "Akkaunt ajratildi")}>Ajratish</button>
              </>
            ) : (
              <>
                <p className="muted small">O'quvchi saytda o'zi ro'yxatdan o'tgan bo'lsa, akkauntini topib bog'lang.</p>
                <label htmlFor="sd-acc">Login yoki email<input id="sd-acc" value={q} onChange={(e) => setQ(e.target.value)} placeholder="kamida 2 harf" /></label>
                {q.length >= 2 && (
                  <ul className="crm-pick">
                    {users?.map((u) => <li key={u.id}><span><b>{u.username}</b> <span className="muted small">{u.email}</span></span><button className="btn green small" onClick={() => save(u.id, `${u.username} akkaunti bog'landi`)}>Bog'lash</button></li>)}
                    {users?.length === 0 && <li className="muted">Bog'lanmagan bunday akkaunt topilmadi.</li>}
                  </ul>
                )}
              </>
            )}
          </div>
          {canManage && <ParentsBox studentId={id!} />}
          <h2 className="sec">Guruhlari</h2>
          <ul className="crm-later">
            {s.enrollments?.map((e) => (
              <li key={e.id}>
                <span><Link to={`/crm/guruhlar/${e.group.id}`}>{e.group.name}</Link> <span className="muted small">{daysText(e.group.days)} · {e.group.start_time}</span></span>
                <span className={"pill" + (e.status === "active" ? "" : " soon")}>{e.status === "active" ? `${e.start_date} dan` : `chiqgan ${e.end_date}`}</span>
                {e.status === "active" && <DiscountEdit eid={e.id} value={e.discount_amount ?? 0} onSaved={() => { qc.invalidateQueries({ queryKey: ["crm-balance", Number(id)] }); qc.invalidateQueries({ queryKey: ["crm-student", id] }); }} />}
              </li>
            ))}
            {s.enrollments?.length === 0 && <li className="muted">Hali guruhga yozilmagan. Guruh sahifasidan qo'shiladi.</li>}
          </ul>
        </div>
      </div>

      {seeMoney && bal && (
        <section>
          <div className="crm-head">
            <h2 className="sec">Hisob va to'lovlar</h2>
            <span className="row-btns"><BalanceBadge v={bal.balance} />{canPay && <Link className="btn green" to={`/crm/tolovlar?student=${s.id}`}>To'lov qabul qilish</Link>}</span>
          </div>
          <BillingTable b={bal} />
          <h3>To'lovlar ({som(bal.paid)})</h3>
          <PaymentsList items={bal.payments} />
        </section>
      )}
    </>
  );
}
