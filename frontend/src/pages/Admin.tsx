import { useState } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { api, STATUS_LABEL, type Progress } from "../api";

type Stats = {
  users: number; new_users_7d: number; active_users_7d: number; lessons_completed: number; quiz_attempts: number;
  lessons_by_course: Record<string, number>;
  hardest_questions: { course: string; key: string; answers: number; accuracy: number; q: string }[];
};
type AUser = { id: number; username: string; email: string; role: string; is_active: boolean; created_at: string; last_login_at: string | null };

export default function Admin() {
  const qc = useQueryClient();
  const [q, setQ] = useState("");
  const [sel, setSel] = useState<number | null>(null);
  const stats = useQuery({ queryKey: ["a-stats"], queryFn: () => api<Stats>("/admin/stats") });
  const users = useQuery({ queryKey: ["a-users", q], queryFn: () => api<{ total: number; items: AUser[] }>(`/admin/users?q=${encodeURIComponent(q)}`) });
  const detail = useQuery({
    queryKey: ["a-user", sel], enabled: sel !== null,
    queryFn: () => api<{ user: AUser; progress: Progress }>(`/admin/users/${sel}`),
  });

  async function patch(id: number, body: object) {
    try { await api(`/admin/users/${id}`, { method: "PATCH", body: JSON.stringify(body) }); } catch (e) { alert((e as Error).message); }
    qc.invalidateQueries({ queryKey: ["a-users"] });
    qc.invalidateQueries({ queryKey: ["a-user"] });
  }
  const s = stats.data;
  return (
    <div className="page">
      <h1>🛠 Admin panel</h1>
      {s && (
        <div className="stats">
          <div><b>{s.users}</b><span>foydalanuvchi</span></div>
          <div><b>{s.new_users_7d}</b><span>yangi (7 kun)</span></div>
          <div><b>{s.active_users_7d}</b><span>faol (7 kun)</span></div>
          <div><b>{s.lessons_completed}</b><span>tugatilgan dars</span></div>
          <div><b>{s.quiz_attempts}</b><span>test urinishi</span></div>
        </div>
      )}
      <section className="block">
        <h2>Foydalanuvchilar</h2>
        <input className="search" placeholder="Ism yoki email bo'yicha qidirish…" value={q} onChange={(e) => setQ(e.target.value)} />
        <div className="tablewrap"><table>
          <thead><tr><th>ID</th><th>Nomi</th><th>Email</th><th>Rol</th><th>Holat</th><th>Oxirgi kirish</th><th /></tr></thead>
          <tbody>
            {users.data?.items.map((u) => (
              <tr key={u.id} className={u.is_active ? "" : "off"}>
                <td>{u.id}</td>
                <td><button className="linkbtn" onClick={() => setSel(u.id)}>{u.username}</button></td>
                <td>{u.email}</td><td>{u.role}</td><td>{u.is_active ? "faol" : "bloklangan"}</td>
                <td>{u.last_login_at ? new Date(u.last_login_at).toLocaleDateString("uz-UZ") : "—"}</td>
                <td className="acts">
                  <button className="btn small ghost-d" onClick={() => patch(u.id, { is_active: !u.is_active })}>{u.is_active ? "Bloklash" : "Faollashtirish"}</button>{" "}
                  <button className="btn small ghost-d" onClick={() => patch(u.id, { role: u.role === "admin" ? "student" : "admin" })}>{u.role === "admin" ? "Admin'likni olish" : "Admin qilish"}</button>
                </td>
              </tr>
            ))}
          </tbody>
        </table></div>
        <p className="muted">Jami: {users.data?.total ?? 0}</p>
      </section>
      {detail.data && (
        <section className="block">
          <h2>{detail.data.user.username} — progress <button className="linkbtn" onClick={() => setSel(null)}>yopish ✕</button></h2>
          {detail.data.progress.courses.map((c) => (
            <div key={c.slug}>
              <p><b>{c.title}</b>: {c.completed_lessons}/{c.total_lessons} dars ({c.percent}%)</p>
              <ul>{c.topics.filter((t) => t.status !== "not_started").map((t) => (
                <li key={t.id}>{t.id}. {t.title}: {t.correct}/{t.answered} — {STATUS_LABEL[t.status]}</li>
              ))}</ul>
            </div>
          ))}
        </section>
      )}
      <section className="block">
        <h2>Eng qiyin savollar (kamida 3 javob)</h2>
        {s?.hardest_questions.length ? (
          <ol>{s.hardest_questions.map((h) => (
            <li key={h.course + h.key}><span dangerouslySetInnerHTML={{ __html: h.q }} /> <span className="muted">· {h.key} · {Math.round(h.accuracy * 100)}% ({h.answers} javob)</span></li>
          ))}</ol>
        ) : <p className="muted">Hali yetarli ma'lumot yo'q.</p>}
      </section>
    </div>
  );
}
