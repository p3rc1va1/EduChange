import { topicById } from "../data/course";
import { useStore, type OneOnOneRequest } from "../state/store";

const SAMPLE: OneOnOneRequest[] = [
  { id: "seed-1", topic: "formula", note: "I keep getting the sign of b wrong.", slot: "Tue 15 Dec, 14:30", status: "accepted", createdAt: 0 },
];

export default function TeacherRequests() {
  const { state, dispatch, notify } = useStore();

  const respond = (r: OneOnOneRequest, status: "accepted" | "declined") => {
    dispatch({ type: "respond", id: r.id, status });
    notify(status === "accepted" ? `Accepted: Emma, ${r.slot}` : "Declined. Emma will be asked to pick another time.");
  };

  const pending = state.requests.filter((r) => r.status === "pending");
  const handled = [...state.requests.filter((r) => r.status !== "pending"), ...SAMPLE];

  return (
    <div className="page" style={{ maxWidth: 820 }}>
      <header className="page-head">
        <div>
          <h1>1-on-1 requests</h1>
          <p>Students ask privately. Accepted requests use your existing consultation hours.</p>
        </div>
      </header>

      <section className="sheet" aria-labelledby="pending-title">
        <h2 id="pending-title">Waiting for you</h2>
        {pending.length === 0 ? (
          <p className="muted" style={{ marginTop: "var(--s2)" }}>
            No requests waiting. Requests from Emma’s view appear here.
          </p>
        ) : (
          pending.map((r) => (
            <div className="request" key={r.id}>
              <div>
                <strong>Emma, {topicById(r.topic).title}</strong>
                <p className="small muted">Asks for {r.slot}. Understanding of this topic: {Math.round(state.mastery[r.topic] * 100)}%</p>
                {r.note && <blockquote>{r.note}</blockquote>}
              </div>
              <div className="row">
                <button type="button" className="btn btn-good" onClick={() => respond(r, "accepted")}>Accept</button>
                <button type="button" className="btn btn-secondary" onClick={() => respond(r, "declined")}>Decline</button>
              </div>
            </div>
          ))
        )}
      </section>

      <section className="sheet" aria-labelledby="handled-title">
        <h2 id="handled-title">Handled</h2>
        {handled.map((r) => (
          <div className="request" key={r.id}>
            <div>
              <strong>{r.id.startsWith("seed") ? "Benas M." : "Emma"}, {topicById(r.topic).title}</strong>
              <p className="small muted">{r.slot}</p>
            </div>
            <span className={`tag ${r.status === "accepted" ? "tag-good" : "tag-ember"}`}>
              {r.status === "accepted" ? "Accepted" : "Declined"}
            </span>
          </div>
        ))}
      </section>
    </div>
  );
}
