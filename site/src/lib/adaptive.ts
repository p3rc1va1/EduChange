import type { Difficulty, Question, TopicId } from "../data/course";

export const SESSION_LENGTH = 5;
export const MASTERY_GAP = 0.5; // below this, a topic counts as a knowledge gap

export function startDifficulty(mastery: number): Difficulty {
  if (mastery < 0.4) return 1;
  if (mastery < 0.7) return 2;
  return 3;
}

/** Correct answers step difficulty up, wrong answers step it down. */
export function nextDifficulty(current: Difficulty, correct: boolean): Difficulty {
  const n = current + (correct ? 1 : -1);
  return Math.max(1, Math.min(3, n)) as Difficulty;
}

/** Pick an unused question in the topic, closest to the target difficulty. */
export function pickQuestion(
  bank: Question[],
  topic: TopicId,
  target: Difficulty,
  used: Set<string>,
): Question | undefined {
  const pool = bank.filter((q) => q.topic === topic && !used.has(q.id));
  if (pool.length === 0) return undefined;
  return [...pool].sort((a, b) => Math.abs(a.difficulty - target) - Math.abs(b.difficulty - target))[0];
}

export function updateMastery(mastery: number, difficulty: Difficulty, correct: boolean): number {
  const delta = correct ? 0.05 + 0.03 * difficulty : -0.06;
  return Math.round(Math.max(0, Math.min(1, mastery + delta)) * 100) / 100;
}

export function xpFor(difficulty: Difficulty, correct: boolean): number {
  return correct ? 10 * difficulty : 2; // a little XP for trying keeps the streak meaningful
}

export function checkAnswer(q: Question, given: string | number): boolean {
  if (q.kind === "choice") return Number(given) === q.answer;
  const value = Number(String(given).replace(",", ".").replace("−", "-").trim());
  if (!Number.isFinite(value)) return false;
  return Math.abs(value - q.answer) <= 0.011;
}

/** The topic with the lowest mastery is recommended next. */
export function weakestTopic(mastery: Record<TopicId, number>): TopicId {
  return (Object.entries(mastery) as [TopicId, number][]).sort((a, b) => a[1] - b[1])[0][0];
}
