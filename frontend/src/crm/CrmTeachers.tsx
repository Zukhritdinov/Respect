import { useState } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { api } from "../api";
import { Msg, send } from "./ui";

type Teacher = { id: number; username: string };
type Acc = { id: number; username: string; email: string };

// Menejer/direktor sayt akkauntiga o'qituvchi rolini beradi yoki oladi.
// Faqat teacher roli — admin/menejer rollari bu yerdan berilmaydi (u «Rollar» bo'limida, direktorda).
export default function CrmTeachers() {
  const qc = useQueryClient();
  const [q, setQ] = useState("");
  const [m, setM] = useState<{ ok: boolean; t: string } | null>(null);
  const { data: teachers, isLoading } = useQuery({ queryKey: ["crm-teachers"], queryFn: () => api<Teacher[]>("/crm/teachers") });
  const { data: cands } = useQuery({
    queryKey: ["crm-teacher-cands", q], enabled: q.length >= 2,
    queryFn: () => api<Acc[]>(`/crm/teacher-candidates?q=${encodeURIComponent(q)}`),
  });
  const refresh = () => { qc.invalidateQueries({ queryKey: ["crm-teachers"] }); qc.invalidateQueries({ queryKey: ["crm-teacher-cands"] }); };

  async function add(u: Acc) {
    try { await send("/crm/teachers", "POST", { user_id: u.id }); setM({ ok: true, t: `${u.username} o'qituvchi qilindi` }); setQ(""); refresh(); }
    catch (err) { setM({ ok: false, t: (err as Error).message }); }
  }
  async function remove(t: Teacher) {
    if (!window.confirm(`${t.username}dan o'qituvchi rolini olib tashlaymizmi?`)) return;
    try { await api(`/crm/teachers/${t.id}`, { method: "DELETE" }); setM({ ok: true, t: `${t.username} ro'yxatdan chiqarildi` }); refresh(); }
    catch (err) { setM({ ok: false, t: (err as Error).message }); }
  }

  return (
    <>
      <p className="crm-eyebrow">O'quv jarayoni</p>
      <h1>O'qituvchilar</h1>
      <p className="muted">O'qituvchini guruhga tayinlashdan oldin shu yerda qo'shing. O'qituvchi avval saytda ro'yxatdan o'tgan bo'lishi kerak.</p>

      <div className="crm-two">
        <div className="crm-form">
          <h3>Hozirgi o'qituvchilar</h3>
          {isLoading ? <p className="muted">Yuklanmoqda…</p> : teachers && teachers.length > 0 ? (
            <ul className="crm-pick">
              {teachers.map((t) => (
                <li key={t.id}>
                  <span><b>{t.username}</b></span>
                  <button className="btn ghost small" onClick={() => remove(t)}>Chiqarish</button>
                </li>
              ))}
            </ul>
          ) : <p className="muted small">Hali o'qituvchi yo'q.</p>}
        </div>

        <div className="crm-form">
          <h3>O'qituvchi qo'shish</h3>
          <p className="muted small">Saytda ro'yxatdan o'tgan akkauntni toping va o'qituvchi qiling. Boshqa rollari (agar bor bo'lsa) saqlanadi.</p>
          <label htmlFor="ct-q">Login yoki email<input id="ct-q" value={q} onChange={(e) => setQ(e.target.value)} placeholder="kamida 2 harf" /></label>
          {q.length >= 2 && (
            <ul className="crm-pick">
              {cands?.map((u) => (
                <li key={u.id}>
                  <span><b>{u.username}</b> <span className="muted small">{u.email}</span></span>
                  <button className="btn green small" onClick={() => add(u)}>O'qituvchi qilish</button>
                </li>
              ))}
              {cands?.length === 0 && <li className="muted">Bunday akkaunt topilmadi (yoki allaqachon o'qituvchi).</li>}
            </ul>
          )}
          <Msg m={m} />
        </div>
      </div>
    </>
  );
}
