import { Link } from "react-router-dom";
import { CLASSMATES, CLASS_INFO, TOPICS, topicById, type TopicId } from "../data/course";
import { MASTERY_GAP } from "../lib/adaptive";
import { useStore } from "../state/store";

// Sequential single-hue scale: lighter = understood, darker coral = needs help.
const LIGHT = [255, 244, 240];
const DARK = [185, 61, 34];
function heat(m: number) {
  const t = Math.max(0, Math.min(1, (0.92 - m) / 0.8));
  const c = LIGHT.map((l, i) => Math.round(l + (DARK[i] - l) * t));
  return { background: `rgb(${c.join(",")})`, color: t > 0.55 ? "#fff" : "#1c1a34" };
}

const SEED_ANSWERS = 418; // answers the class already did this week
const MINUTES_PER_ANSWER = 1.5; // estimated manual grading time

export default function TeacherHome() {
  const { state, dispatch, notify } = useStore();
  const roster = [{ name: "Emma", mastery: state.mastery, me: true }, ...CLASSMATES.map((c) => ({ ...c, me: false }))];

  const gaps = TOPICS.map((t) => ({
    topic: t,
    students: roster.filter((s) => s.mastery[t.id] < MASTERY_GAP),
  }))
    .filter((g) => g.students.length >= 4)
    .sort((a, b) => b.students.length - a.students.length);

  const graded = SEED_ANSWERS + state.answered;
  const hours = ((graded * MINUTES_PER_ANSWER) / 60).toFixed(1);
  const pending = state.requests.filter((r) => r.status === "pending").length;

  const assign = (t: TopicId) => {
    dispatch({ type: "assign", topic: t });
    notify(`Practice assigned: ${topicById(t).title}`);
  };

  const asked = state.asked.length
    ? state.asked
    : [
        { text: "Why are there no real roots when D is negative?", topic: "discriminant" as TopicId, matched: true, at: 0 },
        { text: "What is b in 2x² − 3x − 5?", topic: "formula" as TopicId, matched: true, at: 0 },
      ];

  return (
    <div className="page">
      <header className="page-head">
        <div>
          <p className="muted" style={{ margin: 0 }}>{CLASS_INFO.subject} {CLASS_INFO.group}, {roster.length} students</p>
          <h1>{CLASS_INFO.unit}</h1>
        </div>
        <Link to="/teacher/content" className="btn btn-secondary">Add material</Link>
      </header>

      <p className="summary">
        <span><strong>{graded}</strong> answers graded automatically this week</span>
        <span>about <strong>{hours} h</strong> of marking saved</span>
        <span><strong>{pending}</strong> 1-on-1 {pending === 1 ? "request" : "requests"} waiting</span>
      </p>

      <div className="grid-2">
        <section className="sheet" aria-labelledby="gaps-title">
          <div className="sheet-head">
            <h2 id="gaps-title">Gaps to address before the test</h2>
            <span className="muted small">Below {MASTERY_GAP * 100}% understanding</span>
          </div>
          {gaps.length === 0 ? (
            <p className="muted">No topic has four or more students below {MASTERY_GAP * 100}%. Nothing needs action right now.</p>
          ) : (
            gaps.map((g) => {
              const done = state.assigned.includes(g.topic.id);
              const names = g.students.map((s) => s.name);
              return (
                <div className="gap" key={g.topic.id}>
                  <span className="gap-count" aria-hidden="true">{g.students.length}</span>
                  <div>
                    <strong>{g.students.length} students are struggling with {g.topic.title.toLowerCase()}</strong>
                    <p className="small muted">{names.slice(0, 4).join(", ")}{names.length > 4 ? ` and ${names.length - 4} more` : ""}</p>
                  </div>
                  {done ? (
                    <span className="tag tag-good">Practice assigned</span>
                  ) : (
                    <button type="button" className="btn btn-primary" onClick={() => assign(g.topic.id)}>Assign practice</button>
                  )}
                </div>
              );
            })
          )}
        </section>

        <div className="stack">
          <section className="sheet" aria-labelledby="asked-title">
            <h2 id="asked-title">What students asked the assistant</h2>
            <ul className="list" style={{ marginTop: "var(--s2)" }}>
              {asked.slice(0, 5).map((a, i) => (
                <li key={i}>
                  <span>“{a.text}”</span>
                  {a.matched ? <span className="tag tag-pen">{topicById(a.topic).short}</span> : <span className="tag tag-ember">Not in material</span>}
                </li>
              ))}
            </ul>
          </section>
          <section className="sheet" aria-labelledby="req-title">
            <div className="sheet-head" style={{ marginBottom: 0 }}>
              <h2 id="req-title">1-on-1 requests</h2>
              <Link to="/teacher/requests">Open inbox</Link>
            </div>
            <p className="muted small" style={{ marginTop: "var(--s2)" }}>
              {pending ? `${pending} waiting for your reply.` : "No requests waiting."}
            </p>
          </section>
        </div>
      </div>

      <section className="sheet" aria-labelledby="heat-title">
        <div className="sheet-head">
          <h2 id="heat-title">Understanding by student and topic</h2>
          <div className="legend" aria-hidden="true">
            <span>Understood</span>
            <span className="legend-scale">
              {[0.9, 0.75, 0.6, 0.45, 0.3].map((m) => <i key={m} style={{ background: heat(m).background }} />)}
            </span>
            <span>Needs help</span>
          </div>
        </div>
        <div className="heat-wrap">
          <table className="heat">
            <caption className="visually-hidden">Mastery percentage for each student in each topic</caption>
            <thead>
              <tr>
                <th scope="col">Student</th>
                {TOPICS.map((t) => <th scope="col" key={t.id}>{t.short}</th>)}
              </tr>
            </thead>
            <tbody>
              {roster.map((s) => (
                <tr key={s.name} className={s.me ? "me" : ""}>
                  <th scope="row">{s.name}{s.me ? " (live)" : ""}</th>
                  {TOPICS.map((t) => {
                    const m = s.mastery[t.id];
                    return <td key={t.id} style={heat(m)}>{Math.round(m * 100)}</td>;
                  })}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
