import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { useQueryClient } from "@tanstack/react-query";
import { api, type Lesson, type QuizStart } from "../api";
import Quiz from "./Quiz";
import { loadJsRuntime } from "./legacy";

type Tab = "theory" | "ex" | "quiz";

// JavaScript kursi mavzusi: Nazariya (jonli muharrir) / Mashqlar (brauzerda tekshiriladi) / Test (serverda tekshiriladi)
export default function JsLesson({ slug, lesson, sections, exercises }: { slug: string; lesson: Lesson; sections: number; exercises: number }) {
  const qc = useQueryClient();
  const [tab, setTab] = useState<Tab>("theory");
  const [quiz, setQuiz] = useState<QuizStart | null>(null);
  const [error, setError] = useState("");
  const [exDone, setExDone] = useState<number | null>(null);

  useEffect(() => { setTab("theory"); setQuiz(null); setExDone(null); }, [lesson.id]);

  useEffect(() => {
    const on = (e: Event) => {
      const d = (e as CustomEvent).detail as { type: string; done: number };
      if (d.type === "ex") setTab("ex");
      else if (d.type === "quiz") setTab("quiz");
      else if (d.type === "exdone") setExDone(d.done + 1);
    };
    window.addEventListener("rs-js", on);
    return () => window.removeEventListener("rs-js", on);
  }, []);

  useEffect(() => {
    if (tab === "quiz") return;
    let off = false;
    setError("");
    loadJsRuntime()
      .then(() => { if (!off) setTimeout(() => { if (!off && !window.RS_JS?.mount(lesson.topic, tab)) setError("Mavzu yuklanmadi"); }, 0); })
      .catch((e: Error) => setError(e.message));
    return () => { off = true; };
  }, [tab, lesson.topic]);

  async function startQuiz() { setQuiz(null); setQuiz(await api<QuizStart>(`/courses/${slug}/topics/${lesson.topic}/test`)); }
  useEffect(() => { if (tab === "quiz" && !quiz) startQuiz().catch((e: Error) => setError(e.message)); /* eslint-disable-next-line */ }, [tab]);

  return (
    <>
      <div className="jstabs" role="tablist">
        <button role="tab" aria-selected={tab === "theory"} onClick={() => setTab("theory")}>Nazariya <small>{sections}</small></button>
        <button role="tab" aria-selected={tab === "ex"} onClick={() => setTab("ex")}>Mashqlar <small>{exercises}</small></button>
        <button role="tab" aria-selected={tab === "quiz"} onClick={() => setTab("quiz")}>Test</button>
      </div>
      {error && <p className="err">{error}</p>}
      {tab !== "quiz" ? (
        // Ichini faqat kurs runtime'i boshqaradi (React tegmaydi)
        <div key={tab} id="rs-js-app" className="jscourse" />
      ) : (
        <section className="block">
          <h2>📝 Mavzu testi</h2>
          <p className="muted">Mavzudagi savollardan tasodifiy 20 tasi tanlanadi. Javoblar serverda tekshirilib, o'zlashtirishga qo'shiladi.</p>
          {quiz ? <Quiz key={quiz.seed} start={quiz} submitPath={`/courses/${slug}/topics/${lesson.topic}/test`}
            onDone={() => qc.invalidateQueries({ queryKey: ["progress"] })} retry={startQuiz} /> : !error && <p className="muted">Yuklanmoqda…</p>}
        </section>
      )}
      {exDone !== null && tab === "ex" && <p className="muted">Mashqlar natijasi shu brauzerda saqlanadi.</p>}
      <p className="muted"><Link to={`/kurs/${slug}`}>← Barcha mavzular</Link></p>
    </>
  );
}
