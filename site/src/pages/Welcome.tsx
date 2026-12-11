import { Link } from "react-router-dom";
import bird from "../assets/phoenix.png";

const WALK = [
  { title: "Ms Laura sets up", text: "She adds her notes and slides and picks a video for each topic. AI drafts practice questions and she approves them." },
  { title: "Emma studies", text: "She watches the video, reads the notes and asks the assistant, which answers only from that material." },
  { title: "Emma practises", text: "Questions adapt to her level and are graded instantly. Her phoenix fills with XP." },
  { title: "Gaps show up", text: "Ms Laura sees which topics the class struggles with before the test, not after." },
  { title: "1-on-1 time", text: "Emma asks for help privately. The request lands in Ms Laura's consultation hours." },
];

export default function Welcome() {
  return (
    <>
      <section className="welcome">
        <div>
          <h1>Your teacher’s class, at your own pace.</h1>
          <p className="welcome-lede">
            Phoenix adds a self-paced space to the lessons students already have. It does not replace school.
          </p>
          <div className="welcome-actions">
            <Link to="/student" className="btn btn-primary">Open Emma’s view</Link>
            <Link to="/teacher" className="btn btn-secondary">Open Ms Laura’s view</Link>
          </div>
          <p className="muted small" style={{ marginTop: "var(--s4)", maxWidth: "52ch" }}>
            Tip for the demo: open both views in two tabs. What Emma does shows up for Ms Laura straight away.
          </p>
        </div>
        <div className="welcome-art">
          <img src={bird} alt="" width={2002} height={1832} />
        </div>
      </section>

      <section className="walk" aria-labelledby="walk-title">
        <h2 id="walk-title">How one week works</h2>
        <ol>
          {WALK.map((w, i) => (
            <li key={w.title}>
              <span className="walk-n" aria-hidden="true">{i + 1}</span>
              <h3>{w.title}</h3>
              <p>{w.text}</p>
            </li>
          ))}
        </ol>
      </section>
    </>
  );
}
