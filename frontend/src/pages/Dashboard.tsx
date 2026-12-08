import { Link } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { api, STATUS_LABEL, type Progress } from "../api";
import { useAuth } from "../auth";
import { daysText, endTime, som, uzDate, type Group } from "../crm/ui";
import { BalanceBadge, BillingTable, type Balance } from "../crm/finance";

type MyAtt = { group: { id: number; name: string }; counts: Record<string, number>; percent: number | null; avg_grade: number | null;
  recent: { date: string; status: string; grade: number | null; topic: string | null }[] };
type Child = { student: { id: number; full_name: string }; balance: Balance; groups: Group[]; attendance: MyAtt[] };
const ATT: Record<string, string> = { present: "keldi", late: "kechikdi", absent: "kelmadi", excused: "sababli" };

// Guruhlar ro'yxati + har biriga davomat (o'quvchining o'zi uchun ham, ota-ona farzandi uchun ham)
function GroupsList({ groups, att }: { groups: Group[]; att?: MyAtt[] }) {
  return (
    <div className="mygroups">
      {groups.map((g) => {
        const a = att?.find((x) => x.group.id === g.id);
        return (
          <div key={g.id}>
            <span><b>{g.name}</b> · {g.course.name}</span>
            <span className="muted">{daysText(g.days)}, {g.start_time}–{endTime(g.start_time, g.duration_min)} · {g.room ? `${g.room.name}-xona` : "onlayn"} · o'qituvchi {g.teacher.username}</span>
            {a && a.percent !== null && (
              <span className="att-line">
                Davomat: <b>{a.percent}%</b>{a.avg_grade !== null && <> · o'rtacha baho <b>{a.avg_grade}</b></>}
                <span className="myatt">{a.recent.map((r) => <span key={r.date} className={"st-" + r.status} title={r.topic ?? undefined}>{r.date.slice(5).split("-").reverse().join(".")} {ATT[r.status]}{r.grade ? ` · ${r.grade}` : ""}</span>)}</span>
              </span>
            )}
          </div>
        );
      })}
    </div>
  );
}

export default function Dashboard() {
  const { user } = useAuth();
  const { data, isLoading } = useQuery({ queryKey: ["progress", user?.id], queryFn: () => api<Progress>("/me/progress") });
  // O'quv markazidagi guruhlari (CRM'da profili akkauntga bog'langan bo'lsa)
  const { data: groups } = useQuery({ queryKey: ["my-groups", user?.id], queryFn: () => api<Group[]>("/crm/my-groups") });
  const { data: att } = useQuery({ queryKey: ["my-attendance", user?.id], queryFn: () => api<MyAtt[]>("/crm/my-attendance") });
  const { data: bal } = useQuery({ queryKey: ["my-balance", user?.id], queryFn: () => api<Balance | null>("/crm/my-balance") });
  // Ota-ona bo'lsa — farzandlari
  const { data: children } = useQuery({ queryKey: ["my-children", user?.id], queryFn: () => api<Child[]>("/crm/my-children") });
  if (isLoading || !data) return <p className="center muted">Yuklanmoqda…</p>;
  return (
    <div className="page">
      <h1>Salom, {user?.username}!</h1>
      {children && children.length > 0 && (
        <section>
          <h2 className="sec">Farzandlarim</h2>
          {children.map((c) => (
            <div key={c.student.id} className="child-card">
              <div className="crm-head"><h3>{c.student.full_name}</h3><BalanceBadge v={c.balance.balance} /></div>
              {c.balance.lines.length > 0 && <BillingTable b={c.balance} showGroupLink={false} />}
              {c.balance.payments.filter((p) => !p.voided).length > 0 && (
                <p className="muted small">Oxirgi to'lovlar: {c.balance.payments.filter((p) => !p.voided).slice(0, 5).map((p) => `${uzDate(p.paid_at, false)} — ${som(p.amount)} (${p.method_name})`).join(" · ")}</p>
              )}
              {c.groups.length > 0 ? <GroupsList groups={c.groups} att={c.attendance} /> : <p className="muted small">Faol guruh yo'q.</p>}
            </div>
          ))}
        </section>
      )}
      {bal && bal.lines.length > 0 && (
        <section>
          <div className="crm-head"><h2 className="sec">To'lovlarim</h2><BalanceBadge v={bal.balance} /></div>
          <BillingTable b={bal} showGroupLink={false} />
          {bal.payments.length > 0 && (
            <p className="muted small">Oxirgi to'lovlar: {bal.payments.filter((p) => !p.voided).slice(0, 5).map((p) => `${uzDate(p.paid_at, false)} — ${som(p.amount)} (${p.method_name})`).join(" · ")}</p>
          )}
        </section>
      )}
      {groups && groups.length > 0 && (
        <section>
          <h2 className="sec">Mening guruhlarim</h2>
          <GroupsList groups={groups} att={att} />
        </section>
      )}
      {data.courses.map((c) => {
        const mastered = c.topics.filter((t) => t.status === "mastered").length;
        const started = c.topics.filter((t) => t.status !== "not_started");
        return (
          <section key={c.slug} className="block">
            <h2><Link to={`/kurs/${c.slug}`}>{c.title}</Link></h2>
            <div className="stats">
              <div><b>{c.completed_lessons}/{c.total_lessons}</b><span>tugatilgan darslar</span></div>
              <div><b>{mastered}/{c.topics.length}</b><span>o'zlashtirilgan mavzu</span></div>
              <div><b>{started.length}</b><span>test topshirilgan mavzu</span></div>
            </div>
            <div className="bar"><i style={{ width: `${c.percent}%` }} /></div>
            {started.length === 0 ? <p className="muted">Hali test topshirmagansiz. Darsdagi testlarni yechib ko'ring!</p> : (
              <div className="tablewrap"><table>
                <thead><tr><th>Mavzu</th><th>Darslar</th><th>Javoblar</th><th>Aniqlik</th><th>Holat</th></tr></thead>
                <tbody>
                  {started.map((t) => (
                    <tr key={t.id}>
                      <td><Link to={`/kurs/${c.slug}/mavzu/${t.id}/test`}>{t.emoji} {t.id}. {t.title}</Link></td>
                      <td>{t.lessons_done}/{t.lessons_total}</td>
                      <td>{t.correct}/{t.answered}</td>
                      <td>{t.accuracy === null ? "—" : Math.round(t.accuracy * 100) + "%"}</td>
                      <td><span className={"st st-" + t.status}>{STATUS_LABEL[t.status]}</span></td>
                    </tr>
                  ))}
                </tbody>
              </table></div>
            )}
          </section>
        );
      })}
      {data.review_topics.length > 0 && (
        <section className="block">
          <h2>🔁 Takrorlash kerak</h2>
          <ul>{data.review_topics.map((t) => <li key={t.topic_id}><Link to={`/kurs/${t.course}/mavzu/${t.topic_id}/test`}>{t.title}</Link> — {Math.round(t.accuracy * 100)}%</li>)}</ul>
        </section>
      )}
      <section className="block">
        <h2>🕘 So'nggi testlar</h2>
        {data.recent_attempts.length === 0 ? <p className="muted">Hali yo'q.</p> : (
          <ul>{data.recent_attempts.map((a) => (
            <li key={a.id}>{a.lesson_id ? `${a.lesson_id}-dars` : `${a.topic_id}-mavzu testi`}: <b>{a.score}/{a.total}</b> <span className="muted">· {new Date(a.created_at).toLocaleString("uz-UZ")}</span></li>
          ))}</ul>
        )}
      </section>
    </div>
  );
}
