import { useState } from "react";
import { LESSONS, SUGGESTED, topicById } from "../data/course";
import { useStore } from "../state/store";

export default function TeacherContent() {
  const { state, dispatch, notify } = useStore();
  const [over, setOver] = useState(false);

  const addFiles = (files: FileList | null) => {
    if (!files?.length) return;
    // Demo only: files stay in this browser and are never uploaded anywhere.
    Array.from(files).forEach((f) => dispatch({ type: "upload", upload: { name: f.name, size: f.size, at: Date.now() } }));
    notify(files.length === 1 ? `Added ${files[0].name}` : `Added ${files.length} files`);
  };

  const review = (id: string, approve: boolean) => {
    dispatch({ type: "review", id, approve });
    notify(approve ? "Question approved. Students will see it in practice." : "Question rejected");
  };

  const waiting = SUGGESTED.filter((q) => !state.approved.includes(q.id) && !state.rejected.includes(q.id));
  const approved = SUGGESTED.filter((q) => state.approved.includes(q.id));

  return (
    <div className="page">
      <header className="page-head">
        <div>
          <h1>Content</h1>
          <p>Add what you already use in class. Phoenix drafts practice questions from it, and nothing reaches students until you approve it.</p>
        </div>
      </header>

      <div className="grid-2">
        <section className="sheet stack" aria-labelledby="sugg-title">
          <div className="sheet-head" style={{ marginBottom: 0 }}>
            <h2 id="sugg-title">Questions to review</h2>
            <span className="muted small">{waiting.length} waiting</span>
          </div>
          {waiting.length === 0 && <p className="muted">All drafted questions are reviewed. New drafts appear when you add material.</p>}
          {waiting.map((q) => (
            <article className="suggestion" key={q.id} aria-label={q.prompt}>
              <div className="row" style={{ justifyContent: "space-between" }}>
                <span className="tag tag-pen">{topicById(q.topic).title}</span>
                <span className="muted xs">Drafted from {q.from}</span>
              </div>
              <strong>{q.prompt}</strong>
              {q.kind === "choice" ? (
                <ol type="A">
                  {q.options!.map((o, i) => <li key={o} className={i === q.answer ? "correct" : ""}>{o}{i === q.answer ? " (correct)" : ""}</li>)}
                </ol>
              ) : (
                <p>Answer: <span className="correct">{q.answer}</span></p>
              )}
              <p className="small muted">Worked solution: {q.solution}</p>
              <div className="row">
                <button type="button" className="btn btn-good" onClick={() => review(q.id, true)}>Approve</button>
                <button type="button" className="btn btn-secondary" onClick={() => review(q.id, false)}>Reject</button>
              </div>
            </article>
          ))}
          {approved.length > 0 && (
            <p className="small">
              <strong>{approved.length} approved</strong>, now part of practice: {approved.map((q) => topicById(q.topic).short).join(", ")}.
            </p>
          )}
        </section>

        <div className="stack">
          <section className="sheet stack" aria-labelledby="up-title">
            <h2 id="up-title">Add material</h2>
            <label
              className={`drop ${over ? "is-over" : ""}`}
              onDragOver={(e) => { e.preventDefault(); setOver(true); }}
              onDragLeave={() => setOver(false)}
              onDrop={(e) => { e.preventDefault(); setOver(false); addFiles(e.dataTransfer.files); }}
            >
              <strong>Drop slides, worksheets or a lesson recording</strong>
              <span className="muted small">PDF, PowerPoint or video. In this demo, files stay on your computer.</span>
              <span className="btn btn-secondary">Choose files</span>
              <input type="file" multiple className="visually-hidden" onChange={(e) => addFiles(e.target.files)} />
            </label>
            {state.uploads.length > 0 && (
              <ul className="list">
                {state.uploads.map((u) => (
                  <li key={u.at + u.name}>
                    <span>{u.name}</span>
                    <span className="tag tag-ember">Drafting questions</span>
                  </li>
                ))}
              </ul>
            )}
          </section>

          <section className="sheet" aria-labelledby="lib-title">
            <h2 id="lib-title">Class library</h2>
            <ul className="list" style={{ marginTop: "var(--s2)" }}>
              {LESSONS.map((l) => (
                <li key={l.id}>
                  <span>{l.title}</span>
                  <span className="muted xs">YouTube video, notes, {l.materials.length} {l.materials.length === 1 ? "file" : "files"}</span>
                </li>
              ))}
            </ul>
          </section>
        </div>
      </div>
    </div>
  );
}
