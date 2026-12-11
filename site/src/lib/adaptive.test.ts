import { describe, expect, it } from "vitest";
import { QUESTIONS } from "../data/course";
import { checkAnswer, nextDifficulty, pickQuestion, startDifficulty, updateMastery, weakestTopic } from "./adaptive";

describe("adaptive practice", () => {
  it("starts easier for weaker students", () => {
    expect(startDifficulty(0.3)).toBe(1);
    expect(startDifficulty(0.5)).toBe(2);
    expect(startDifficulty(0.9)).toBe(3);
  });

  it("steps difficulty within 1..3", () => {
    expect(nextDifficulty(1, false)).toBe(1);
    expect(nextDifficulty(1, true)).toBe(2);
    expect(nextDifficulty(3, true)).toBe(3);
    expect(nextDifficulty(2, false)).toBe(1);
  });

  it("never repeats a question and prefers the target difficulty", () => {
    const used = new Set<string>();
    const first = pickQuestion(QUESTIONS, "discriminant", 2, used)!;
    expect(first.difficulty).toBe(2);
    used.add(first.id);
    const second = pickQuestion(QUESTIONS, "discriminant", 2, used)!;
    expect(second.id).not.toBe(first.id);
  });

  it("returns undefined when a topic runs out of questions", () => {
    const used = new Set(QUESTIONS.filter((q) => q.topic === "graphs").map((q) => q.id));
    expect(pickQuestion(QUESTIONS, "graphs", 1, used)).toBeUndefined();
  });

  it("keeps mastery between 0 and 1", () => {
    expect(updateMastery(0.98, 3, true)).toBe(1);
    expect(updateMastery(0.02, 1, false)).toBe(0);
  });

  it("accepts numeric answers with commas and typographic minus", () => {
    const q5 = QUESTIONS.find((q) => q.id === "q5")!;
    expect(checkAnswer(q5, "−0,27")).toBe(true);
    expect(checkAnswer(q5, "0.27")).toBe(false);
    expect(checkAnswer(q5, "abc")).toBe(false);
  });

  it("recommends the weakest topic", () => {
    expect(weakestTopic({ factorise: 0.8, solve: 0.7, formula: 0.45, discriminant: 0.3, graphs: 0.55 })).toBe("discriminant");
  });
});
