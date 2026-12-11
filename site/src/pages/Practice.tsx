import { useEffect, useRef, useState } from "react";
import { Link, useParams } from "react-router-dom";
import RequestDialog from "../components/RequestDialog";
import { LESSONS, TOPICS, type Difficulty, type Question, type TopicId } from "../data/course";
import { SESSION_LENGTH, checkAnswer, nextDifficulty, pickQuestion, startDifficulty, updateMastery, xpFor } from "../lib/adaptive";
import { useStore } from "../state/store";
import NotFound from "./NotFound";

interface Result { correct: boolean; xp: number }

function DifficultyPips({ level }: { level: Difficulty }) {
  return (
    <span className="difficulty" role="img" aria-label={`Difficulty ${level} of 3`}>
      {[1, 2, 3].map((n) => <i key={n} className={n <= level ? "on" : ""} />)}
    </span>
  );
}

export default function Practice() {
  const { topic: raw } = useParams();
  const topic = TOPICS.find((t) => t.id === raw);
  if (!topic) return <NotFound />;
  return <Session key={topic.id} topic={topic.id} title={topic.title} />;
}

function Session({ topic, title }: { topic: TopicId; title: string }) {
  const { state, dispatch, bank } = useStore();
  const [startMastery] = useState(() => state.mastery[topic]); // fixed for the session summary
  const used = useRef(new Set<string>());
  const [difficulty, setDifficulty] = useState<Difficulty>(startDifficulty(startMastery));
  const [question, setQuestion] = useState<Question | undefined>(() => {
    const q = pickQuestion(bank, topic, startDifficulty(startMastery), used.current);
    if (q) used.current.add(q.id);
    return q;
  });
  const [given, setGiven] = useState<string>("");
  const [result, setResult] = useState<Result | null>(null);
  const [history, setHistory] = useState<Result[]>([]);
  const [asking, setAsking] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);
  const feedbackRef = useRef<HTMLDivElement>(null);

  const finished = history.length >= SESSION_LENGTH || (!question && history.length > 0);

  useEffect(() => {
    if (result) feedbackRef.current?.focus();
  }, [result]);

  const check = () => {
    if (!question || given === "") return;
    const correct = checkAnswer(question, given);
    const xp = xpFor(question.difficulty, correct);
    const mastery = updateMastery(state.mastery[topic], question.difficulty, correct);
    dispatch({ type: "answer", topic, mastery, xp });
    setResult({ correct, xp });
  };

  const next = () => {
    if (!question || !result) return;
    const h = [...history, result];
    setHistory(h);
    const d = nextDifficulty(question.difficulty, result.correct);
    setDifficulty(d);
    const q = h.length < SESSION_LENGTH ? pickQuestion(bank, topic, d, used.current) : undefined;
    if (q) used.current.add(q.id);
    setQuestion(q);
    setGiven("");
    setResult(null);
    window.setTimeout(() => inputRef.current?.focus(), 0);
  };

  const sessionXp = history.reduce((s, r) => s + r.xp, 0);
  const right = history.filter((r) => r.correct).length;
  const mastery = state.mastery[topic];
  const lesson = question ? LESSONS.find((l) => l.id === question.ref.lesson) : undefined;

  return (
    <div className="page practice">
      <header className="page-head">
        <div>
          <p className="muted" style={{ margin: 0 }}><Link to="/student">Home</Link> / Practice</p>
          <h1>{title}</h1>
        </div>
        <div className="steps" aria-label={`Question ${Math.min(history.length + 1, SESSION_LENGTH)} of ${SESSION_LENGTH}`}>
          {Array.from({ length: SESSION_LENGTH }, (_, i) => {
            const r = history[i];
            const cls = r ? (r.correct ? "done-good" : "done-bad") : i === history.length && !finished ? "now" : "";
            return <span key={i} className={cls} />;
          })}
        </div>
      </header>

      {finished ? (
        <section className="sheet stack" aria-labelledby="done-title">
          <h2 id="done-title" style={{ fontSize: "var(--t-xl)" }}>
            {right} of {history.length} right. +{sessionXp} XP
          </h2>
          <p>
            Your understanding of {title.toLowerCase()} moved from {Math.round(startMastery * 100)}% to{" "}
            <strong>{Math.round(mastery * 100)}%</strong>.{" "}
            {mastery < 0.5
              ? "Ms Laura can see this topic is still hard for you. A 1-on-1 slot could help."
              : "Nice work. Ms Laura's class view has updated."}
          </p>
          <div className="row">
            <Link to="/student" className="btn btn-primary">Back to home</Link>
            <Link to={`/student/lesson/${LESSONS.find((l) => l.topic === topic)!.id}`} className="btn btn-secondary">Watch the lesson</Link>
            {mastery < 0.5 && <button type="button" className="btn btn-secondary" onClick={() => setAsking(true)}>Request 1-on-1 time</button>}
          </div>
        </section>
      ) : question ? (
        <section className="sheet" aria-labelledby="q-text">
          <div className="row" style={{ justifyContent: "space-between" }}>
            <span className="muted small">
              Question {history.length + 1} of {SESSION_LENGTH} <DifficultyPips level={difficulty} />
            </span>
            {question.source === "ai-approved" && <span className="tag tag-pen">Approved by Ms Laura</span>}
          </div>
          <p id="q-text" className="question">{question.prompt}</p>

          <form onSubmit={(e) => { e.preventDefault(); if (result) next(); else check(); }}>
            {question.kind === "choice" ? (
              <div className="options" role="group" aria-labelledby="q-text">
                {question.options!.map((o, i) => {
                  const state = result ? (i === question.answer ? "is-right" : String(i) === given ? "is-wrong" : "") : "";
                  return (
                    <button type="button" key={o} className={`option ${state}`} aria-pressed={given === String(i)}
                      disabled={!!result} onClick={() => setGiven(String(i))}>
                      <span className="option-key" aria-hidden="true">{String.fromCharCode(65 + i)}</span>
                      {o}
                    </button>
                  );
                })}
              </div>
            ) : (
              <div className="field">
                <label htmlFor="answer">Your answer</label>
                <input id="answer" ref={inputRef} className="input answer-input" inputMode="decimal" autoComplete="off"
                  value={given} disabled={!!result} onChange={(e) => setGiven(e.target.value)} />
              </div>
            )}

            {result && (
              <div ref={feedbackRef} tabIndex={-1} className={`feedback ${result.correct ? "feedback-good" : "feedback-bad"}`} role="status">
                <h3>{result.correct ? "Correct" : "Not quite"} <span className="xp-pop">+{result.xp} XP</span></h3>
                <p>{question.solution}</p>
                {!result.correct && (
                  <p className="small">
                    The next question will be a step easier.{" "}
                    {lesson && <Link to={`/student/lesson/${lesson.id}?note=${encodeURIComponent(question.ref.note)}`}>See Ms Laura’s notes: {question.ref.note}</Link>}
                  </p>
                )}
              </div>
            )}

            <div className="practice-foot">
              {!result && <span className="small muted">Hint: {question.hint}</span>}
              {result && <span />}
              {result ? (
                <button type="submit" className="btn btn-primary">{history.length + 1 >= SESSION_LENGTH ? "See results" : "Next question"}</button>
              ) : (
                <button type="submit" className="btn btn-primary" disabled={given === ""}>Check answer</button>
              )}
            </div>
          </form>
        </section>
      ) : (
        <section className="sheet stack">
          <h2>No questions left for this topic</h2>
          <p className="muted">Ms Laura hasn’t added more questions yet. Try another topic.</p>
          <Link to="/student" className="btn btn-secondary" style={{ alignSelf: "flex-start" }}>Back to home</Link>
        </section>
      )}

      <RequestDialog open={asking} onClose={() => setAsking(false)} topic={topic} />
    </div>
  );
}
