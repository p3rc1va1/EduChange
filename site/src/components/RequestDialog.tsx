import { useEffect, useRef, useState } from "react";
import { CONSULTATION_SLOTS, TOPICS, type TopicId } from "../data/course";
import { useStore } from "../state/store";

interface Props {
  open: boolean;
  onClose: () => void;
  topic?: TopicId;
}

export default function RequestDialog({ open, onClose, topic }: Props) {
  const ref = useRef<HTMLDialogElement>(null);
  const { dispatch, notify } = useStore();
  const [chosenTopic, setTopic] = useState<TopicId>(topic ?? "discriminant");
  const [slot, setSlot] = useState(CONSULTATION_SLOTS[1]);
  const [note, setNote] = useState("");

  useEffect(() => {
    const d = ref.current;
    if (!d) return;
    if (open && !d.open) {
      setTopic(topic ?? "discriminant");
      setNote("");
      d.showModal();
    }
    if (!open && d.open) d.close();
  }, [open, topic]);

  const send = (e: React.FormEvent) => {
    e.preventDefault();
    dispatch({
      type: "request",
      request: { id: crypto.randomUUID(), topic: chosenTopic, note: note.trim(), slot, status: "pending", createdAt: Date.now() },
    });
    notify("Request sent to Ms Laura");
    onClose();
  };

  return (
    <dialog ref={ref} onClose={onClose} aria-labelledby="req-title">
      <form className="dialog-body" onSubmit={send}>
        <div>
          <h2 id="req-title">Request 1-on-1 time</h2>
          <p className="muted small" style={{ marginTop: 6 }}>
            Only Ms Laura sees this. It goes into her consultation hours, so there is no extra cost.
          </p>
        </div>

        <div className="field">
          <label htmlFor="req-topic">Topic</label>
          <select id="req-topic" className="select" value={chosenTopic} onChange={(e) => setTopic(e.target.value as TopicId)}>
            {TOPICS.map((t) => <option key={t.id} value={t.id}>{t.title}</option>)}
          </select>
        </div>

        <fieldset className="field" style={{ border: 0, padding: 0, margin: 0 }}>
          <legend style={{ fontWeight: 700, fontSize: "var(--t-s)", marginBottom: 6 }}>Ms Laura's consultation hours</legend>
          <div className="slots">
            {CONSULTATION_SLOTS.map((s) => (
              <button type="button" key={s} className="slot" aria-pressed={slot === s} onClick={() => setSlot(s)}>{s}</button>
            ))}
          </div>
        </fieldset>

        <div className="field">
          <label htmlFor="req-note">What do you want to go through? <span className="muted">(optional)</span></label>
          <textarea id="req-note" className="textarea" value={note} onChange={(e) => setNote(e.target.value)}
            placeholder="For example: I get lost when D is negative." />
        </div>

        <div className="dialog-foot">
          <button type="button" className="btn btn-secondary" onClick={onClose}>Cancel</button>
          <button type="submit" className="btn btn-primary">Send request</button>
        </div>
      </form>
    </dialog>
  );
}
