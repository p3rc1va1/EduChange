// Scripted study assistant. In the real product this is an LLM that retrieves
// passages from the teacher's uploaded material (RAG). For the demo, answers are
// written in advance and matched by keywords, so the demo never fails live.

import type { TopicId } from "./course";

export interface AssistantAnswer {
  text: string[];
  cite?: { lesson: string; note: string; label: string };
}

interface Intent {
  keys: string[];
  topics?: TopicId[];
  answer: AssistantAnswer;
}

const INTENTS: Intent[] = [
  {
    keys: ["no real root", "no roots", "negative", "d < 0", "d<0", "why no"],
    answer: {
      text: [
        "In the formula, the discriminant D = b² − 4ac sits under the square root.",
        "If D is negative, you would need the square root of a negative number. That is not a real number, so the ± step can't be done and there are no real roots.",
        "On the graph, this means the parabola never crosses the x-axis.",
      ],
      cite: { lesson: "l4", note: "Why D < 0 has no real roots", label: "Lesson 4 notes: Why D < 0 has no real roots" },
    },
  },
  {
    keys: ["discriminant", "what is d", "b² − 4ac", "b^2-4ac", "b2-4ac", "how many roots", "how many solutions"],
    answer: {
      text: [
        "The discriminant is D = b² − 4ac. It tells you how many real roots an equation has, before you solve it:",
        "D > 0: two different roots. D = 0: one repeated root. D < 0: no real roots.",
        "Example from class: x² − 6x + 9 = 0 gives D = 36 − 36 = 0, so there is one root, x = 3.",
      ],
      cite: { lesson: "l4", note: "Three cases", label: "Lesson 4 notes: Three cases" },
    },
  },
  {
    keys: ["a, b", "a b c", "which is b", "what is b", "what is a", "what is c", "sign", "minus"],
    answer: {
      text: [
        "Write the equation as ax² + bx + c = 0 and read the numbers with their signs.",
        "For 2x² − 3x − 5 = 0: a = 2, b = −3, c = −5. A common mistake is dropping the minus sign on b.",
      ],
      cite: { lesson: "l3", note: "Reading a, b and c", label: "Lesson 3 notes: Reading a, b and c" },
    },
  },
  {
    keys: ["formula", "quadratic formula", "±", "plus minus", "when do i use"],
    answer: {
      text: [
        "The quadratic formula is x = (−b ± √(b² − 4ac)) / 2a.",
        "Use it when you can't find a whole-number pair to factorise, like x² + 4x + 1 = 0.",
        "Work in steps: write a, b and c, work out b² − 4ac, then do the + and − versions separately.",
      ],
      cite: { lesson: "l3", note: "The formula", label: "Lesson 3 notes: The formula" },
    },
  },
  {
    keys: ["factoris", "factor", "brackets", "pair"],
    answer: {
      text: [
        "For x² + bx + c, look for two numbers that multiply to c and add to b.",
        "x² + 5x + 6: 2 × 3 = 6 and 2 + 3 = 5, so it becomes (x + 2)(x + 3).",
        "If c is negative, one of the two numbers is negative.",
      ],
      cite: { lesson: "l1", note: "Finding the pair of numbers", label: "Lesson 1 notes: Finding the pair of numbers" },
    },
  },
  {
    keys: ["zero", "= 0", "solve", "solving", "roots"],
    answer: {
      text: [
        "Move everything to one side so the equation equals 0, then factorise.",
        "If a product is 0, one of the brackets must be 0: (x − 2)(x − 3) = 0 gives x = 2 or x = 3.",
      ],
      cite: { lesson: "l2", note: "The zero-product rule", label: "Lesson 2 notes: The zero-product rule" },
    },
  },
  {
    keys: ["vertex", "turning point", "maximum", "minimum", "graph", "parabola", "open"],
    answer: {
      text: [
        "For y = ax² + bx + c, the vertex is at x = −b / 2a.",
        "If a > 0 the parabola opens up and the vertex is a minimum; if a < 0 it opens down and the vertex is a maximum.",
      ],
      cite: { lesson: "l5", note: "The vertex", label: "Lesson 5 notes: The vertex" },
    },
  },
];

export const SUGGESTED_PROMPTS: Record<TopicId, string[]> = {
  factorise: ["How do I find the pair of numbers?", "What if c is negative?"],
  solve: ["Why do I need = 0 first?", "How do I solve by factorising?"],
  formula: ["When do I use the formula?", "What is b in 2x² − 3x − 5?"],
  discriminant: ["Why are there no real roots when D is negative?", "What does the discriminant tell me?"],
  graphs: ["How do I find the vertex?", "When does a parabola open down?"],
};

export const FALLBACK: AssistantAnswer = {
  text: [
    "I can only answer from Ms Laura's material for this unit, and I couldn't find that topic in it.",
    "Try asking about factorising, the formula, the discriminant or graphs. Or request 1-on-1 time and ask Ms Laura directly.",
  ],
};

export function answerFor(question: string): { answer: AssistantAnswer; matched: boolean } {
  const qn = question.toLowerCase();
  for (const intent of INTENTS) {
    if (intent.keys.some((k) => qn.includes(k))) return { answer: intent.answer, matched: true };
  }
  return { answer: FALLBACK, matched: false };
}
