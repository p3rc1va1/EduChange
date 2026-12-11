import { useState } from "react";
import { Link } from "react-router-dom";
import PhoenixMeter from "../components/PhoenixMeter";
import RequestDialog from "../components/RequestDialog";
import { CLASS_INFO, LESSONS, TOPICS, lessonForTopic, topicById } from "../data/course";
import { MASTERY_GAP, weakestTopic } from "../lib/adaptive";
import { formatDuration } from "../lib/format";
import { useStore } from "../state/store";

export default function StudentHome() {
  const { state } = useStore();
  const [asking, setAsking] = useState(false);
  const next = weakestTopic(state.mastery);
  const assigned = state.assigned.filter((t) => state.mastery[t] < 0.75);
  const latest = state.requests[0];

  return (
    <div className="page">
      <header className="page-head">
        <div>
          <p className="muted" style={{ margin: 0 }}>{CLASS_INFO.subject} {CLASS_INFO.group} with {CLASS_INFO.teacher}</p>
          <h1>Hi Emma</h1>
        </div>
        <button type="button" className="btn btn-secondary" onClick={() => setAsking(true)}>Request 1-on-1 time</button>
      </header>

      <PhoenixMeter />

      {assigned.map((t) => (
        <div className="notice notice-pen" key={t}>
          <div>
            <strong>Ms Laura assigned practice: {topicById(t).title}</strong>
            <p className="small">Several students found this topic hard, so she added it for the class.</p>
          </div>
          <Link to={`/student/practice/${t}`} className="btn btn-primary">Start practice</Link>
        </div>
      ))}

      {latest && (
        <div className={`notice ${latest.status === "accepted" ? "notice-good" : latest.status === "declined" ? "notice-ember" : "notice-pen"}`}>
          <div>
            <strong>
              {latest.status === "pending" && `1-on-1 request sent: ${topicById(latest.topic).title}`}
              {latest.status === "accepted" && `Ms Laura will see you on ${latest.slot}`}
              {latest.status === "declined" && "Ms Laura can't make that time"}
            </strong>
            <p className="small">
              {latest.status === "pending" && `Waiting for Ms Laura to confirm ${latest.slot}.`}
              {latest.status === "accepted" && `Topic: ${topicById(latest.topic).title}. Bring your practice questions.`}
              {latest.status === "declined" && "Pick another time from her consultation hours."}
            </p>
          </div>
          {latest.status === "declined" && (
            <button type="button" className="btn btn-secondary" onClick={() => setAsking(true)}>Choose another time</button>
          )}
        </div>
      )}

      <div className="grid-2">
        <section className="sheet" aria-labelledby="unit-title">
          <div className="sheet-head">
            <h2 id="unit-title">{CLASS_INFO.unit}</h2>
            <span className="muted small">Your understanding by topic</span>
          </div>
          <ul className="topics">
            {TOPICS.map((t) => {
              const m = state.mastery[t.id];
              const low = m < MASTERY_GAP;
              return (
                <li className="topic" key={t.id}>
                  <span className="topic-name">
                    {t.title}
                    {t.id === next && <span className="tag tag-coral" style={{ marginLeft: 8 }}>Next up</span>}
                  </span>
                  <span className={`bar ${low ? "bar-low" : ""}`} role="img" aria-label={`${Math.round(m * 100)}%`}>
                    <span style={{ width: `${m * 100}%` }} />
                  </span>
                  <span className="num">{Math.round(m * 100)}%</span>
                  <Link to={`/student/practice/${t.id}`} className="btn btn-quiet" aria-label={`Practise ${t.title}`}>Practise</Link>
                </li>
              );
            })}
          </ul>
        </section>

        <div className="stack">
          <section className="sheet" aria-labelledby="next-title">
            <h2 id="next-title">Recommended for you</h2>
            <p style={{ margin: "var(--s2) 0 var(--s4)" }} className="muted">
              {topicById(next).title} is your weakest topic. Watch the video and Ms Laura’s notes, then try five questions.
            </p>
            <div className="row">
              <Link to={`/student/lesson/${lessonForTopic(next).id}`} className="btn btn-secondary">Watch the lesson</Link>
              <Link to={`/student/practice/${next}`} className="btn btn-primary">Practise now</Link>
            </div>
          </section>

          <section className="sheet" aria-labelledby="lessons-title">
            <h2 id="lessons-title">Video lessons</h2>
            <ul className="list" style={{ marginTop: "var(--s2)" }}>
              {LESSONS.map((l) => (
                <li key={l.id}>
                  <Link to={`/student/lesson/${l.id}`}>{l.title}</Link>
                  <span className="muted xs">{formatDuration(l.video.seconds)}</span>
                </li>
              ))}
            </ul>
          </section>
        </div>
      </div>

      <RequestDialog open={asking} onClose={() => setAsking(false)} topic={next} />
    </div>
  );
}
