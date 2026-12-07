import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { useQueryClient } from "@tanstack/react-query";
import { api, type QuizStart } from "../api";
import Quiz from "../components/Quiz";

export default function TopicTestPage() {
  const { slug = "", topicId = "" } = useParams();
  const qc = useQueryClient();
  const [quiz, setQuiz] = useState<QuizStart | null>(null);
  const [err, setErr] = useState("");

  async function load() {
    setQuiz(null);
    try { setQuiz(await api<QuizStart>(`/courses/${slug}/topics/${topicId}/test`)); } catch (e) { setErr((e as Error).message); }
  }
  useEffect(() => { load(); /* eslint-disable-next-line */ }, [slug, topicId]);

  return (
    <div className="page narrow">
      <p className="crumbs"><Link to={`/kurs/${slug}`}>← Kursga qaytish</Link></p>
      <h1>📝 {topicId}-mavzu yakuniy testi</h1>
      <p className="muted">Savollar mavzu darslaridan tasodifiy tanlanadi. Natijangiz o'zlashtirish hisobiga qo'shiladi.</p>
      {err && <p className="err">{err}</p>}
      {!quiz && !err && <p className="muted">Yuklanmoqda…</p>}
      {quiz && <Quiz key={quiz.seed} start={quiz} submitPath={`/courses/${slug}/topics/${topicId}/test`}
        onDone={() => qc.invalidateQueries({ queryKey: ["progress"] })} retry={load} />}
    </div>
  );
}
