import { useState } from "react";
import { Link } from "react-router-dom";
import { post, type QuizResult, type QuizStart } from "../api";

type Props = { start: QuizStart; submitPath: string; onDone?: (r: QuizResult) => void; retry: () => void };

export default function Quiz({ start, submitPath, onDone, retry }: Props) {
  const [picked, setPicked] = useState<(number | null)[]>(() => start.questions.map(() => null));
  const [res, setRes] = useState<QuizResult | null>(null);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");

  async function submit() {
    setBusy(true); setErr("");
    try {
      const r = await post<QuizResult>(submitPath, { seed: start.seed, sig: start.sig, answers: picked });
      setRes(r); onDone?.(r);
    } catch (e) { setErr((e as Error).message); }
    setBusy(false);
  }

  const answered = picked.filter((p) => p !== null).length;
  return (
    <div className="quiz">
      {start.questions.map((q, qi) => (
        <div className="qcard" key={q.key}>
          <p className="qtext"><b>{qi + 1}.</b> <span dangerouslySetInnerHTML={{ __html: q.q }} /></p>
          {q.options.map((o, oi) => {
            const r = res?.results[qi];
            const cls = r ? (oi === r.correct_index ? "opt right" : oi === r.selected ? "opt wrong" : "opt") : picked[qi] === oi ? "opt sel" : "opt";
            return (
              <label key={oi} className={cls}>
                <input type="radio" name={q.key} disabled={!!res} checked={picked[qi] === oi}
                  onChange={() => setPicked(picked.map((p, i) => (i === qi ? oi : p)))} />
                <span dangerouslySetInnerHTML={{ __html: o }} />
              </label>
            );
          })}
          {res?.results[qi]?.explanation && (
            <p className={"expl " + (res.results[qi].correct ? "good" : "err")}>
              <b>{res.results[qi].correct ? "To'g'ri!" : "Noto'g'ri."}</b> {res.results[qi].explanation}
            </p>
          )}
        </div>
      ))}
      {err && <p className="err">{err}</p>}
      {!res ? (
        <button className="btn green" disabled={busy || answered === 0} onClick={submit}>
          Tekshirish ({answered}/{start.questions.length})
        </button>
      ) : (
        <div className="result">
          <h3>Natija: {res.score} / {res.total}</h3>
          <p className="muted">
            {res.saved ? "Natija saqlandi va kabinetingizdagi o'zlashtirish hisobiga qo'shildi."
              : <>Natija saqlanmadi — <Link to="/kirish">kiring</Link>, shunda progressingiz yuritiladi.</>}
          </p>
          <button className="btn yellow" onClick={retry}>Qayta topshirish</button>
        </div>
      )}
    </div>
  );
}
