import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { api, post, type CourseFull, type Lesson, type Progress, type QuizResult, type QuizStart } from "../api";
import { useAuth } from "../auth";
import Quiz from "../components/Quiz";
import Exercises from "../components/Exercises";
import JsLesson from "../components/JsLesson";
import { initSimulators } from "../components/legacy";
import { initJsLive } from "../components/jsLive";
import { initSqlLive } from "../components/sqlLive";
import { initCssLive } from "../components/cssLive";
import { initPyLive } from "../components/pyLive";

export default function LessonPage() {
  const { slug = "", lessonId = "" } = useParams();
  const { user } = useAuth();
  const qc = useQueryClient();
  const nav = useNavigate();
  const [quiz, setQuiz] = useState<QuizStart | null>(null);
  const [side, setSide] = useState(false);

  const { data: course } = useQuery({ queryKey: ["course", slug], queryFn: () => api<CourseFull>(`/courses/${slug}`) });
  const { data: l, error, isLoading } = useQuery({ queryKey: ["lesson", slug, lessonId], queryFn: () => api<Lesson>(`/courses/${slug}/lessons/${lessonId}`) });
  const { data: prog } = useQuery({ queryKey: ["progress", user?.id], queryFn: () => api<Progress>("/me/progress"), enabled: !!user });
  const done = new Set(prog?.courses.find((c) => c.slug === slug)?.completed_ids ?? []);

  useEffect(() => { setQuiz(null); setSide(false); window.scrollTo(0, 0); }, [lessonId]);
  useEffect(() => {
    if (l?.has_init) {
      const id = window.setTimeout(() => initSimulators(l.id), 0); // HTML DOMga tushgach
      return () => clearTimeout(id);
    }
  }, [l]);

  useEffect(() => { if (l?.html) return initJsLive(); }, [l]); // "Ishga tushirish" tugmalari
  useEffect(() => { if (l?.html) initSqlLive(); }, [l]); // SQL misollari
  useEffect(() => { if (l?.html) return initCssLive(); }, [l]); // CSS kursi: jonli muharrir va mashq tekshiruvi
  useEffect(() => { if (l?.html) return initPyLive(); }, [l]); // Aiogram kursi: Python mashqlarini Pyodide bilan tekshirish

  async function startQuiz() { setQuiz(await api<QuizStart>(`/courses/${slug}/lessons/${lessonId}/quiz`)); }
  async function toggleDone() {
    if (!user) return nav("/kirish", { state: { from: location.pathname } });
    if (done.has(lessonId)) await api(`/me/complete/${slug}/${lessonId}`, { method: "DELETE" });
    else await post("/me/complete", { course: slug, lesson_id: lessonId });
    qc.invalidateQueries({ queryKey: ["progress"] });
  }
  function afterQuiz(_r: QuizResult) { qc.invalidateQueries({ queryKey: ["progress"] }); }

  if (error) return <div className="page narrow center"><h1>Dars topilmadi</h1><Link to={`/kurs/${slug}`}>Kursga qaytish</Link></div>;
  const topic = course?.topics.find((t) => t.id === l?.topic);
  const isLastOfTopic = !l?.interactive && topic && topic.lessons[topic.lessons.length - 1].id === lessonId;

  return (
    <div className="lesson-layout">
      <button className="side-toggle" onClick={() => setSide(!side)}>☰ Mavzular</button>
      <aside className={"side" + (side ? " open" : "")}>
        <h4><Link to={`/kurs/${slug}`}>{course?.icon} {course?.title}</Link></h4>
        {course?.topics.map((t) => (
          <details key={t.id} open={t.id === l?.topic}>
            <summary>{t.emoji} {t.id}. {t.title}</summary>
            {t.lessons.map((x) => (
              <Link key={x.id} to={`/kurs/${slug}/dars/${x.id}`} className={x.id === lessonId ? "on" : ""}>
                {done.has(x.id) ? "✓ " : ""}{x.id} {x.title}
              </Link>
            ))}
          </details>
        ))}
      </aside>
      <article className="content">
        {isLoading || !l ? <p className="muted">Yuklanmoqda…</p> : (
          <>
            <p className="crumbs"><Link to={`/kurs/${slug}`}>{course?.title}</Link> › {topic?.title}</p>
            <h1>{l.id} — {l.title}</h1>
            {l.interactive ? (
              <JsLesson slug={slug} lesson={l}
                sections={topic?.lessons.find((x) => x.id === l.id)?.sections ?? 0}
                exercises={topic?.lessons.find((x) => x.id === l.id)?.exercises as unknown as number ?? 0} />
            ) : (
              <>
            {/* Mazmun faqat o'zimizning serverdan (kontent fayllari) keladi */}
              <div className="lesson" dangerouslySetInnerHTML={{ __html: l.html }} />
              <Exercises key={l.id} slug={slug} lessonId={l.id} items={l.exercises} kinds={l.exercise_kinds} />
              {/* Test savollari hali yozilmagan darsda test bloki ko'rsatilmaydi */}
              {l.quiz_count > 0 && (
                <section className="block">
                  <h2>📝 Dars testi</h2>
                  {!quiz ? (
                    <button className="btn green" onClick={startQuiz}>Testni boshlash ({l.quiz_count} savol)</button>
                  ) : (
                    <Quiz key={quiz.seed} start={quiz} submitPath={`/courses/${slug}/lessons/${l.id}/quiz`} onDone={afterQuiz} retry={startQuiz} />
                  )}
                </section>
              )}
              {isLastOfTopic && topic && (topic.homework || topic.lessons.some((x) => x.quiz > 0)) && (
                <section className="block">
                  {topic.homework && <div className="lesson" dangerouslySetInnerHTML={{ __html: topic.homework }} />}
                  {topic.lessons.some((x) => x.quiz > 0) && <Link className="btn yellow" to={`/kurs/${slug}/mavzu/${topic.id}/test`}>🏁 Mavzu yakuniy testi</Link>}
                </section>
              )}
              </>
            )}
            <div className="lnav">
              {l.prev ? <Link className="btn ghost-d" to={`/kurs/${slug}/dars/${l.prev}`}>← {l.prev}</Link> : <span />}
              <button className={"btn " + (done.has(l.id) ? "ghost-d" : "green")} onClick={toggleDone}>
                {done.has(l.id) ? "✓ Tugatilgan (bekor qilish)" : "Darsni tugatdim"}
              </button>
              {l.next ? <Link className="btn green" to={`/kurs/${slug}/dars/${l.next}`}>{l.next} →</Link> : <span />}
            </div>
          </>
        )}
      </article>
    </div>
  );
}
