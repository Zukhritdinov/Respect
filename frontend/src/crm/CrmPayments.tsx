import { useEffect, useState } from "react";
import { useOutletContext, useSearchParams } from "react-router-dom";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "../api";
import type { CrmMe } from "./CrmLayout";
import { BalanceBadge, METHODS, PaymentsList, type Balance, type Pay } from "./finance";
import { Msg, send, som, today, type Student } from "./ui";
import { Donut, StatCard, somShort } from "./charts";

// To'lov usullari uchun kategorik palitra (validator: yashil/ko'k/coral/binafsha — hammasi PASS)
const MC: Record<string, string> = { cash: "var(--green)", card: "#2563A8", click: "var(--coral)", payme: "#7C3AED" };

type Kassa = { from: string; to: string; items: Pay[]; total: number; by_method: Record<string, number>; count: number };

export default function CrmPayments() {
  const me = useOutletContext<CrmMe>();
  const canVoid = me.permissions.includes("payments.storno");
  const qc = useQueryClient();
  const [params] = useSearchParams();
  const [student, setStudent] = useState<{ id: number; full_name: string } | null>(null);
  const [q, setQ] = useState("");
  const { data: found } = useQuery({ queryKey: ["crm-students-search", q], enabled: q.length >= 2 && !student,
    queryFn: () => api<{ items: Student[] }>(`/crm/students?q=${encodeURIComponent(q)}&limit=8`) });
  const { data: bal } = useQuery({ queryKey: ["crm-balance", student?.id], enabled: !!student, queryFn: () => api<Balance>(`/crm/students/${student!.id}/balance`) });
  const [amount, setAmount] = useState("");
  const [method, setMethod] = useState("cash");
  const [paidAt, setPaidAt] = useState(today());
  const [note, setNote] = useState("");
  const [msg, setMsg] = useState<{ ok: boolean; t: string } | null>(null);
  const [from, setFrom] = useState(today());
  const [to, setTo] = useState(today());
  const { data: kassa } = useQuery({ queryKey: ["crm-kassa", from, to], queryFn: () => api<Kassa>(`/crm/payments?from=${from}&to=${to}`) });
  const [voiding, setVoiding] = useState<Pay | null>(null);
  const [reason, setReason] = useState("");
  const [vmsg, setVmsg] = useState<{ ok: boolean; t: string } | null>(null);

  // O'quvchi sahifasidan "To'lov qabul qilish" bilan kelinsa — o'quvchi oldindan tanlangan
  useEffect(() => {
    const sid = params.get("student");
    if (sid) api<Student>(`/crm/students/${sid}`).then((s) => setStudent({ id: s.id, full_name: s.full_name })).catch(() => {});
  }, [params]);
  useEffect(() => { if (bal && bal.balance < 0 && !amount) setAmount(String(-bal.balance)); }, [bal]); // eslint-disable-line react-hooks/exhaustive-deps

  async function pay(e: React.FormEvent) {
    e.preventDefault();
    if (!student) return;
    setMsg(null);
    try {
      const r = await send<Pay & { balance: number }>("/crm/payments", "POST", { student_id: student.id, amount: Number(amount), method, paid_at: paidAt, note: note || null });
      setMsg({ ok: true, t: `${som(r.amount)} qabul qilindi. Yangi balans: ${r.balance < 0 ? "qarz " + som(-r.balance) : som(r.balance)}` });
      setAmount(""); setNote("");
      ["crm-balance", "crm-kassa", "crm-debtors", "crm-fin-summary", "crm-student"].forEach((k) => qc.invalidateQueries({ queryKey: [k] }));
    } catch (err) { setMsg({ ok: false, t: (err as Error).message }); }
  }
  async function doVoid(e: React.FormEvent) {
    e.preventDefault();
    if (!voiding) return;
    setVmsg(null);
    try {
      await send(`/crm/payments/${voiding.id}/void`, "POST", { reason });
      setVmsg({ ok: true, t: `${som(voiding.amount)} to'lovi bekor qilindi` });
      setVoiding(null); setReason("");
      ["crm-balance", "crm-kassa", "crm-debtors", "crm-fin-summary"].forEach((k) => qc.invalidateQueries({ queryKey: [k] }));
    } catch (err) { setVmsg({ ok: false, t: (err as Error).message }); }
  }

  return (
    <>
      <p className="crm-eyebrow">Moliya</p>
      <h1>To'lovlar</h1>
      <div className="crm-two">
        <form className="crm-form" onSubmit={pay}>
          <h3>To'lov qabul qilish</h3>
          {student ? (
            <div className="picked">
              <span><b>{student.full_name}</b> {bal && <BalanceBadge v={bal.balance} />}</span>
              <button type="button" className="btn ghost small" onClick={() => { setStudent(null); setAmount(""); setMsg(null); }}>Boshqa o'quvchi</button>
            </div>
          ) : (
            <>
              <label htmlFor="p-q">O'quvchi<input id="p-q" value={q} onChange={(e) => setQ(e.target.value)} placeholder="Ism yoki telefon (kamida 2 harf)" /></label>
              {q.length >= 2 && (
                <ul className="crm-pick">
                  {found?.items.map((s) => <li key={s.id}><span><b>{s.full_name}</b> <span className="muted small">{s.phone ?? ""}</span></span><button type="button" className="btn green small" onClick={() => setStudent({ id: s.id, full_name: s.full_name })}>Tanlash</button></li>)}
                  {found?.items.length === 0 && <li className="muted">Topilmadi.</li>}
                </ul>
              )}
            </>
          )}
          <div className="row2">
            <label htmlFor="p-amount">Summa (so'm)<input id="p-amount" type="number" min={1} step={1} required value={amount} onChange={(e) => setAmount(e.target.value)} /></label>
            <label htmlFor="p-date">Sana<input id="p-date" type="date" max={today()} required value={paidAt} onChange={(e) => setPaidAt(e.target.value)} /></label>
          </div>
          <fieldset><legend>Usul</legend>
            {METHODS.map(([k, t]) => <label key={k} className={"day wide" + (method === k ? " on" : "")}><input type="radio" name="p-method" checked={method === k} onChange={() => setMethod(k)} />{t}</label>)}
          </fieldset>
          <label htmlFor="p-note">Izoh<input id="p-note" maxLength={200} value={note} onChange={(e) => setNote(e.target.value)} placeholder="Masalan: dekabr uchun" /></label>
          <button className="btn green" disabled={!student}>Qabul qilish</button>
          <Msg m={msg} />
        </form>

        <div>
          <h2 className="sec">Kassa</h2>
          <div className="crm-filters">
            <label htmlFor="k-from" className="inline">dan <input id="k-from" type="date" value={from} max={to} onChange={(e) => setFrom(e.target.value)} /></label>
            <label htmlFor="k-to" className="inline">gacha <input id="k-to" type="date" value={to} min={from} max={today()} onChange={(e) => setTo(e.target.value)} /></label>
          </div>
          {kassa && (
            <>
              <div className="kpi-row">
                <StatCard tone="green" label={`Jami · ${kassa.count} ta to'lov`} value={som(kassa.total)} />
              </div>
              {kassa.total > 0 ? (
                <div className="chart-card" style={{ marginTop: "12px" }}>
                  <h3>To'lov usullari</h3>
                  <p className="cc-sub">Tanlangan davr</p>
                  <Donut center={somShort(kassa.total)} sub="jami" fmt={somShort}
                    slices={METHODS.map(([k, t]) => ({ label: t, value: kassa.by_method[k] ?? 0, color: MC[k] })).filter((s) => s.value > 0)} />
                </div>
              ) : <p className="muted">Bu davrda to'lov qabul qilinmagan.</p>}
            </>
          )}
        </div>
      </div>

      {voiding && (
        <form className="crm-form wide" onSubmit={doVoid}>
          <h3>To'lovni bekor qilish: {voiding.student?.full_name}, {som(voiding.amount)}</h3>
          <p className="muted small">To'lov o'chirilmaydi — «bekor qilingan» bo'lib qoladi va jamiga kirmaydi. Sababi jurnalga yoziladi.</p>
          <label htmlFor="v-reason">Sabab<input id="v-reason" required minLength={3} maxLength={200} value={reason} onChange={(e) => setReason(e.target.value)} placeholder="Masalan: summa xato kiritildi" /></label>
          <div className="row-btns"><button className="btn danger">Bekor qilish</button><button type="button" className="btn ghost" onClick={() => setVoiding(null)}>Yopish</button></div>
        </form>
      )}
      <Msg m={vmsg} />
      <h2 className="sec">Davrdagi to'lovlar</h2>
      {kassa && <PaymentsList items={kassa.items} onVoid={canVoid ? (p) => { setVoiding(p); setVmsg(null); } : undefined} />}
    </>
  );
}
