// Bosh sahifadagi «Ariza qoldirish» formasi: ism, telefon, kurs. Kirish shart emas.
// "website" maydoni odamga ko'rinmaydi — uni faqat botlar to'ldiradi, server bunday arizani saqlamaydi.
import { useState } from "react";
import { api, type Course } from "../api";

export default function LeadForm({ courses }: { courses: Course[] }) {
  const [f, setF] = useState({ full_name: "", phone: "", course: "", website: "" });
  const [state, setState] = useState<"idle" | "sending" | "done">("idle");
  const [err, setErr] = useState("");

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setErr("");
    setState("sending");
    try {
      await api("/leads", { method: "POST", body: JSON.stringify({ ...f, course: f.course || null, website: f.website || null }) });
      setState("done");
    } catch (x) {
      setErr((x as Error).message);
      setState("idle");
    }
  }

  if (state === "done")
    return (
      <div className="lead-box done" role="status">
        <h2>Rahmat, arizangiz qabul qilindi!</h2>
        <p className="muted">Menejerimiz tez orada siz bilan bog'lanadi.</p>
      </div>
    );

  return (
    <form className="lead-box" onSubmit={submit}>
      <div>
        <h2>O'quv markazimizda o'qimoqchimisiz?</h2>
        <p className="muted">Ariza qoldiring — menejerimiz qo'ng'iroq qilib, guruhlar va narxlar haqida aytib beradi.</p>
      </div>
      <div className="lead-fields">
        <label htmlFor="l-name">Ismingiz<input id="l-name" required minLength={2} maxLength={120} value={f.full_name} onChange={(e) => setF({ ...f, full_name: e.target.value })} placeholder="Sardor Karimov" autoComplete="name" /></label>
        <label htmlFor="l-phone">Telefon<input id="l-phone" type="tel" required value={f.phone} onChange={(e) => setF({ ...f, phone: e.target.value })} placeholder="+998 90 123 45 67" autoComplete="tel" /></label>
        <label htmlFor="l-course">Qaysi kurs?
          <select id="l-course" value={f.course} onChange={(e) => setF({ ...f, course: e.target.value })}>
            <option value="">Hali bilmayman</option>
            {courses.map((c) => <option key={c.slug} value={c.title}>{c.title}</option>)}
          </select>
        </label>
        <label className="hp" aria-hidden="true">Sayt<input tabIndex={-1} autoComplete="off" value={f.website} onChange={(e) => setF({ ...f, website: e.target.value })} /></label>
        <button className="btn yellow" disabled={state === "sending"}>{state === "sending" ? "Yuborilmoqda…" : "Ariza qoldirish"}</button>
      </div>
      {err && <p className="err small" role="alert">{err}</p>}
    </form>
  );
}
