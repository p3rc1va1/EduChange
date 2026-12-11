import { useEffect, useRef, useState } from "react";
import { Link, useParams, useSearchParams } from "react-router-dom";
import RequestDialog from "../components/RequestDialog";
import { LESSONS, topicById } from "../data/course";
import { SUGGESTED_PROMPTS, answerFor, type AssistantAnswer } from "../data/assistant";
import { formatDuration } from "../lib/format";
import { useStore } from "../state/store";
import NotFound from "./NotFound";

type Msg = { from: "me"; text: string } | { from: "ai"; answer: AssistantAnswer; matched: boolean };

export default function LessonPage() {
  const { id } = useParams();
  const [params, setParams] = useSearchParams();
  const lesson = LESSONS.find((l) => l.id === id);
  const { dispatch } = useStore();
  const [messages, setMessages] = useState<Msg[]>([]);
  const [draft, setDraft] = useState("");
  const [thinking, setThinking] = useState(false);
  const [asking, setAsking] = useState(false);
  const listRef = useRef<HTMLDivElement>(null);
  const notesRef = useRef<HTMLElement>(null);

  useEffect(() => {
    setMessages([]);
  }, [id]);

  useEffect(() => {
    listRef.current?.scrollTo({ top: listRef.current.scrollHeight, behavior: "smooth" });
  }, [messages, thinking]);

  if (!lesson) return <NotFound />;
  const noteIndex = Math.max(0, lesson.notes.findIndex((n) => n.title === params.get("note")));
  const note = lesson.notes[noteIndex];

  const showNote = (title: string, scroll = false) => {
    setParams({ note: title }, { replace: true });
    if (scroll) notesRef.current?.scrollIntoView({ behavior: "smooth", block: "start" });
  };

  const ask = (text: string) => {
    const t = text.trim();
    if (!t || thinking) return;
    setMessages((m) => [...m, { from: "me", text: t }]);
    setDraft("");
    setThinking(true);
    const { answer, matched } = answerFor(t);
    dispatch({ type: "ask", asked: { text: t, topic: lesson.topic, matched, at: Date.now() } });
    window.setTimeout(() => {
      setMessages((m) => [...m, { from: "ai", answer, matched }]);
      setThinking(false);
    }, 700);
  };

  const { video } = lesson;

  return (
    <div className="page" style={{ maxWidth: 1280 }}>
      <header className="page-head">
        <div>
          <p className="muted" style={{ margin: 0 }}>
            <Link to="/student">Home</Link> / {topicById(lesson.topic).title}
          </p>
          <h1>{lesson.title}</h1>
        </div>
        <Link to={`/student/practice/${lesson.topic}`} className="btn btn-primary">Practise this topic</Link>
      </header>

      <div className="lesson-layout">
        <div className="stack">
          <figure className="video">
            <div className="video-frame">
              <iframe
                src={`https://www.youtube-nocookie.com/embed/${video.youtubeId}?rel=0&modestbranding=1`}
                title={`${video.title} by ${video.channel}`}
                loading="lazy"
                allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; fullscreen"
                referrerPolicy="strict-origin-when-cross-origin"
                allowFullScreen
              />
            </div>
            <figcaption className="video-caption">
              <div>
                <strong>{video.title}</strong>
                <p className="small muted">
                  {video.channel} on YouTube, {formatDuration(video.seconds)}. Assigned by Ms Laura on {lesson.date}.
                </p>
              </div>
              <a className="small" href={`https://www.youtube.com/watch?v=${video.youtubeId}`} target="_blank" rel="noreferrer">
                Open on YouTube<span className="visually-hidden"> (opens in a new tab)</span>
              </a>
            </figcaption>
          </figure>

          <section className="sheet" aria-labelledby="notes-title" ref={notesRef}>
            <div className="sheet-head">
              <h2 id="notes-title">Ms Laura’s notes</h2>
              <span className="muted small">From the lesson on {lesson.date}</span>
            </div>
            <div className="note-tabs" role="tablist" aria-label="Notes">
              {lesson.notes.map((n, i) => (
                <button key={n.title} type="button" role="tab" id={`tab-${i}`} aria-controls="note-panel"
                  aria-selected={i === noteIndex} className="note-tab" onClick={() => showNote(n.title)}>
                  {n.title}
                </button>
              ))}
            </div>
            <div className="board" id="note-panel" role="tabpanel" aria-labelledby={`tab-${noteIndex}`}>
              {note.board.map((line) => <div className="board-line" key={line}>{line}</div>)}
            </div>
          </section>

          <section className="sheet" aria-labelledby="materials-title">
            <h2 id="materials-title">Materials</h2>
            <ul className="list" style={{ marginTop: "var(--s2)" }}>
              {lesson.materials.map((m) => (
                <li key={m}>
                  <span>{m}</span>
                  <span className="muted xs">Uploaded by Ms Laura</span>
                </li>
              ))}
            </ul>
          </section>
        </div>

        <section className="sheet assistant" aria-labelledby="ai-title">
          <div className="assistant-head">
            <h2 id="ai-title">Ask about this lesson</h2>
            <p className="muted xs">Answers come only from Ms Laura’s material and show where to find it.</p>
          </div>

          <div className="messages" ref={listRef} aria-live="polite">
            {messages.length === 0 && (
              <p className="muted small">Stuck on something from the video or the notes? Ask it here, in your own words.</p>
            )}
            {messages.map((m, i) =>
              m.from === "me" ? (
                <div className="msg msg-me" key={i}>{m.text}</div>
              ) : (
                <div className="msg msg-ai" key={i}>
                  {m.answer.text.map((p) => <p key={p}>{p}</p>)}
                  {m.answer.cite && (
                    m.answer.cite.lesson === lesson.id ? (
                      <button type="button" className="cite" onClick={() => showNote(m.answer.cite!.note, true)}>
                        {m.answer.cite.label}
                      </button>
                    ) : (
                      <Link className="cite" to={`/student/lesson/${m.answer.cite.lesson}?note=${encodeURIComponent(m.answer.cite.note)}`}>
                        {m.answer.cite.label}
                      </Link>
                    )
                  )}
                  {!m.matched && (
                    <button type="button" className="btn btn-secondary" style={{ alignSelf: "flex-start" }} onClick={() => setAsking(true)}>
                      Request 1-on-1 time
                    </button>
                  )}
                </div>
              ),
            )}
            {thinking && <p className="typing">Searching Ms Laura’s material…</p>}
          </div>

          <div className="prompts">
            {SUGGESTED_PROMPTS[lesson.topic].map((p) => (
              <button type="button" className="prompt-chip" key={p} onClick={() => ask(p)}>{p}</button>
            ))}
          </div>
          <form className="composer" onSubmit={(e) => { e.preventDefault(); ask(draft); }}>
            <label htmlFor="ask" className="visually-hidden">Your question</label>
            <input id="ask" className="input" value={draft} onChange={(e) => setDraft(e.target.value)} placeholder="Type your question" autoComplete="off" />
            <button type="submit" className="btn btn-primary" disabled={!draft.trim() || thinking}>Ask</button>
          </form>
        </section>
      </div>

      <RequestDialog open={asking} onClose={() => setAsking(false)} topic={lesson.topic} />
    </div>
  );
}
