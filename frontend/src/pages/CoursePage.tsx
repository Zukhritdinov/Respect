import { Link, useParams } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { api, STATUS_LABEL, type CourseFull, type Progress } from "../api";
import { useAuth } from "../auth";

export default function CoursePage() {
  const { slug = "" } = useParams();
  const { user } = useAuth();
  const { data: c, isLoading, error } = useQuery({ queryKey: ["course", slug], queryFn: () => api<CourseFull>(`/courses/${slug}`) });
  const { data: prog } = useQuery({ queryKey: ["progress", user?.id], queryFn: () => api<Progress>("/me/progress"), enabled: !!user });

  if (isLoading) return <p className="center muted">Yuklanmoqda…</p>;
  if (error || !c) return <div className="page narrow center"><h1>Kurs topilmadi</h1><Link to="/">Bosh sahifa</Link></div>;
  if (c.status === "soon")
    return (
      <div className="page narrow center">
        <div className="cicon big">{c.icon}</div>
        <h1>{c.title}</h1>
        <p>{c.description}</p>
        <p className="badge soon">Bu kurs tez orada qo'shiladi</p>
        <p><Link to="/" className="btn green">Boshqa kurslar</Link></p>
      </div>
    );

  const cp = prog?.courses.find((x) => x.slug === slug);
  const done = new Set(cp?.completed_ids ?? []);
  const tp = new Map(cp?.topics.map((t) => [t.id, t]));
  const first = c.topics[0]?.lessons[0]?.id;
  return (
    <div className="page">
      <div className="course-head"><span className="cicon">{c.icon}</span><h1>{c.title}</h1></div>
      <p className="lead">{c.description}</p>
      {cp && (
        <div className="progress-card">
          <b>{cp.completed_lessons} / {cp.total_lessons} dars</b> ({cp.percent}%)
          <div className="bar"><i style={{ width: `${cp.percent}%` }} /></div>
        </div>
      )}
      {first && <Link className="btn green big" to={`/kurs/${slug}/dars/${first}`}>Boshlash →</Link>}
      {!user && <p className="muted">Progressni saqlash uchun <Link to="/royxatdan-otish">ro'yxatdan o'ting</Link>.</p>}
      <div className="topics">
        {c.topics.map((t, ti) => {
          const p = tp.get(t.id);
          return (
            <div key={t.id}>
              {t.group && t.group !== c.topics[ti - 1]?.group && <h2 className="sec">{t.group}</h2>}
            <details className="topic">
              <summary>
                <span className="temoji">{t.emoji}</span>
                <span className="ttitle"><b>{t.id}.</b> {t.title}</span>
                {p && p.status !== "not_started" && <span className={"st st-" + p.status}>{STATUS_LABEL[p.status]}</span>}
                <span className="tcount">{p ? `${p.lessons_done}/` : ""}{t.lessons.length} dars</span>
              </summary>
              <p className="muted tdesc">{t.description}</p>
              <ul className="lessons">
                {t.lessons.map((l) => (
                  <li key={l.id}>
                    <Link to={`/kurs/${slug}/dars/${l.id}`}>{done.has(l.id) ? "✅" : "▫️"} {l.id} — {l.title}</Link>
                  </li>
                ))}
              </ul>
              {t.lessons.some((x) => x.quiz > 0) && <Link className="btn yellow small" to={`/kurs/${slug}/mavzu/${t.id}/test`}>📝 Mavzu testi</Link>}
            </details>
            </div>
          );
        })}
      </div>
    </div>
  );
}
