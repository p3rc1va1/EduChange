import { createContext, useCallback, useContext, useEffect, useMemo, useReducer, useState, type ReactNode } from "react";
import { QUESTIONS, SUGGESTED, type Question, type TopicId } from "../data/course";

// ------------------------------------------------------------------ types
export type RequestStatus = "pending" | "accepted" | "declined";

export interface OneOnOneRequest {
  id: string;
  topic: TopicId;
  note: string;
  slot: string;
  status: RequestStatus;
  createdAt: number;
}

export interface AskedQuestion {
  text: string;
  topic: TopicId;
  matched: boolean;
  at: number;
}

export interface Upload {
  name: string;
  size: number;
  at: number;
}

export interface DemoState {
  version: number;
  xp: number;
  weekXp: number;
  weekGoal: number;
  streak: number;
  mastery: Record<TopicId, number>;
  answered: number; // answers graded this session (adds to the class total)
  practicedToday: boolean;
  requests: OneOnOneRequest[];
  asked: AskedQuestion[];
  approved: string[];
  rejected: string[];
  uploads: Upload[];
  assigned: TopicId[];
}

const VERSION = 1;
const KEY = "phoenix-demo-state";

export const initialState: DemoState = {
  version: VERSION,
  xp: 1240,
  weekXp: 120,
  weekGoal: 200,
  streak: 4,
  mastery: { factorise: 0.82, solve: 0.7, formula: 0.46, discriminant: 0.32, graphs: 0.56 },
  answered: 0,
  practicedToday: false,
  requests: [],
  asked: [],
  approved: [],
  rejected: [],
  uploads: [],
  assigned: [],
};

// ------------------------------------------------------------------ actions
type Action =
  | { type: "answer"; topic: TopicId; mastery: number; xp: number }
  | { type: "request"; request: OneOnOneRequest }
  | { type: "respond"; id: string; status: RequestStatus }
  | { type: "ask"; asked: AskedQuestion }
  | { type: "review"; id: string; approve: boolean }
  | { type: "upload"; upload: Upload }
  | { type: "assign"; topic: TopicId }
  | { type: "reset" };

function reducer(state: DemoState, action: Action): DemoState {
  switch (action.type) {
    case "answer":
      return {
        ...state,
        xp: state.xp + action.xp,
        weekXp: state.weekXp + action.xp,
        streak: state.practicedToday ? state.streak : state.streak + 1,
        practicedToday: true,
        answered: state.answered + 1,
        mastery: { ...state.mastery, [action.topic]: action.mastery },
      };
    case "request":
      return { ...state, requests: [action.request, ...state.requests] };
    case "respond":
      return { ...state, requests: state.requests.map((r) => (r.id === action.id ? { ...r, status: action.status } : r)) };
    case "ask":
      return { ...state, asked: [action.asked, ...state.asked].slice(0, 50) };
    case "review":
      return action.approve
        ? { ...state, approved: [...state.approved, action.id] }
        : { ...state, rejected: [...state.rejected, action.id] };
    case "upload":
      return { ...state, uploads: [action.upload, ...state.uploads] };
    case "assign":
      return state.assigned.includes(action.topic) ? state : { ...state, assigned: [...state.assigned, action.topic] };
    case "reset":
      return initialState;
  }
}

function load(): DemoState {
  try {
    const raw = localStorage.getItem(KEY);
    if (!raw) return initialState;
    const parsed = JSON.parse(raw) as DemoState;
    return parsed.version === VERSION ? { ...initialState, ...parsed } : initialState;
  } catch {
    return initialState;
  }
}

// ------------------------------------------------------------------ context
interface Store {
  state: DemoState;
  dispatch: (a: Action) => void;
  bank: Question[];
  toast: string | null;
  notify: (msg: string) => void;
}

const Ctx = createContext<Store | null>(null);

export function StoreProvider({ children }: { children: ReactNode }) {
  const [state, dispatch] = useReducer(reducer, undefined, load);
  const [toast, setToast] = useState<string | null>(null);

  useEffect(() => {
    localStorage.setItem(KEY, JSON.stringify(state));
  }, [state]);

  // Keep two open tabs (student and teacher) in sync during a live demo.
  useEffect(() => {
    const onStorage = (e: StorageEvent) => {
      if (e.key === KEY) window.location.reload();
    };
    window.addEventListener("storage", onStorage);
    return () => window.removeEventListener("storage", onStorage);
  }, []);

  const notify = useCallback((msg: string) => {
    setToast(msg);
    window.setTimeout(() => setToast((t) => (t === msg ? null : t)), 3200);
  }, []);

  const bank = useMemo(
    () => [...QUESTIONS, ...SUGGESTED.filter((q) => state.approved.includes(q.id))],
    [state.approved],
  );

  const value = useMemo(() => ({ state, dispatch, bank, toast, notify }), [state, bank, toast, notify]);
  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}

export function useStore() {
  const s = useContext(Ctx);
  if (!s) throw new Error("useStore must be used inside StoreProvider");
  return s;
}
