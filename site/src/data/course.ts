// Demo content for one class: Mathematics 10B, unit "Quadratic equations".
// Everything here stands in for material a teacher would upload.

export type TopicId = "factorise" | "solve" | "formula" | "discriminant" | "graphs";

export interface Topic {
  id: TopicId;
  title: string;
  short: string;
}

export const TOPICS: Topic[] = [
  { id: "factorise", title: "Factorising quadratics", short: "Factorising" },
  { id: "solve", title: "Solving by factorising", short: "Solving" },
  { id: "formula", title: "The quadratic formula", short: "Formula" },
  { id: "discriminant", title: "The discriminant", short: "Discriminant" },
  { id: "graphs", title: "Graphs of parabolas", short: "Graphs" },
];

export const topicById = (id: TopicId) => TOPICS.find((t) => t.id === id)!;

export const CLASS_INFO = {
  subject: "Mathematics",
  group: "10B",
  unit: "Quadratic equations",
  teacher: "Ms Laura",
  student: "Emma",
};

export interface Note {
  title: string;
  board: string[]; // what Ms Laura wrote on the board for this point
}

export interface Video {
  youtubeId: string;
  title: string;
  channel: string;
  seconds: number;
}

export interface Lesson {
  id: string;
  topic: TopicId;
  title: string;
  date: string;
  video: Video;
  notes: Note[];
  materials: string[];
}

export const LESSONS: Lesson[] = [
  {
    id: "l1",
    topic: "factorise",
    title: "Factorising x² + bx + c",
    date: "18 Nov",
    video: { youtubeId: "B3bWbon_5WY", title: "Factoring Trinomials - Quick & Simple", channel: "The Organic Chemistry Tutor", seconds: 1172 },
    notes: [
      { title: "Why we factorise", board: ["x² + 5x + 6", "= (x + 2)(x + 3)"] },
      { title: "Finding the pair of numbers", board: ["product = c = 6", "sum = b = 5", "2 × 3 = 6, 2 + 3 = 5"] },
      { title: "When c is negative", board: ["x² + x − 12", "= (x + 4)(x − 3)"] },
    ],
    materials: ["Lesson 1 slides.pdf", "Factorising worksheet.pdf"],
  },
  {
    id: "l2",
    topic: "solve",
    title: "Solving by factorising",
    date: "20 Nov",
    video: { youtubeId: "qeByhTF8WEw", title: "How To Solve Quadratic Equations By Factoring - Quick & Simple!", channel: "The Organic Chemistry Tutor", seconds: 749 },
    notes: [
      { title: "The zero-product rule", board: ["if a · b = 0", "then a = 0 or b = 0"] },
      { title: "Worked example", board: ["x² − 5x + 6 = 0", "(x − 2)(x − 3) = 0", "x = 2 or x = 3"] },
      { title: "Rearrange to = 0 first", board: ["x² = 4x", "x² − 4x = 0", "x(x − 4) = 0"] },
    ],
    materials: ["Lesson 2 slides.pdf"],
  },
  {
    id: "l3",
    topic: "formula",
    title: "The quadratic formula",
    date: "25 Nov",
    video: { youtubeId: "IlNAJl36-10", title: "How To Solve Quadratic Equations Using The Quadratic Formula", channel: "The Organic Chemistry Tutor", seconds: 355 },
    notes: [
      { title: "When factorising fails", board: ["x² + 4x + 1 = 0", "no whole-number pair works"] },
      { title: "The formula", board: ["x = (−b ± √(b² − 4ac)) / 2a"] },
      { title: "Reading a, b and c", board: ["2x² − 3x − 5 = 0", "a = 2, b = −3, c = −5"] },
      { title: "Worked example", board: ["x = (3 ± √(9 + 40)) / 4", "x = (3 ± 7) / 4", "x = 2.5 or x = −1"] },
    ],
    materials: ["Lesson 3 slides.pdf", "Formula practice sheet.pdf"],
  },
  {
    id: "l4",
    topic: "discriminant",
    title: "The discriminant",
    date: "27 Nov",
    video: { youtubeId: "6fU9ZgwbU74", title: "How To Determine The Discriminant of a Quadratic Equation", channel: "The Organic Chemistry Tutor", seconds: 185 },
    notes: [
      { title: "The part under the root", board: ["D = b² − 4ac"] },
      { title: "Three cases", board: ["D > 0  two real roots", "D = 0  one repeated root", "D < 0  no real roots"] },
      { title: "Why D < 0 has no real roots", board: ["√(negative) is not a real number", "so the ± step cannot be done"] },
    ],
    materials: ["Lesson 4 slides.pdf"],
  },
  {
    id: "l5",
    topic: "graphs",
    title: "Graphs of parabolas",
    date: "2 Dec",
    video: { youtubeId: "Hq2Up_1Ih5E", title: "Graphing Quadratic Functions in Vertex & Standard Form - Axis of Symmetry - Word Problems", channel: "The Organic Chemistry Tutor", seconds: 2820 },
    notes: [
      { title: "Shape of y = ax² + bx + c", board: ["a > 0  opens up", "a < 0  opens down"] },
      { title: "Roots on the graph", board: ["roots = where the curve crosses y = 0"] },
      { title: "The vertex", board: ["x = −b / 2a"] },
    ],
    materials: ["Lesson 5 slides.pdf", "Graph paper template.pdf"],
  },
];

export const lessonForTopic = (t: TopicId) => LESSONS.find((l) => l.topic === t)!;

// ------------------------------------------------------------------ questions
export type Difficulty = 1 | 2 | 3;

export interface Question {
  id: string;
  topic: TopicId;
  difficulty: Difficulty;
  prompt: string;
  kind: "choice" | "number";
  options?: string[];
  answer: number; // option index for choice, value for number
  hint: string;
  solution: string;
  ref: { lesson: string; note: string };
  source?: "teacher" | "ai-approved";
}

const q = (x: Question) => x;

export const QUESTIONS: Question[] = [
  // factorise
  q({ id: "f1", topic: "factorise", difficulty: 1, kind: "choice", prompt: "Factorise x² + 5x + 6.", options: ["(x + 2)(x + 3)", "(x + 1)(x + 6)", "(x − 2)(x − 3)", "(x + 5)(x + 1)"], answer: 0, hint: "Find two numbers that multiply to 6 and add to 5.", solution: "2 × 3 = 6 and 2 + 3 = 5, so x² + 5x + 6 = (x + 2)(x + 3).", ref: { lesson: "l1", note: "Finding the pair of numbers" } }),
  q({ id: "f2", topic: "factorise", difficulty: 2, kind: "choice", prompt: "Factorise x² + x − 12.", options: ["(x − 4)(x + 3)", "(x + 4)(x − 3)", "(x + 6)(x − 2)", "(x − 6)(x + 2)"], answer: 1, hint: "The product is −12, so one number is negative.", solution: "4 × (−3) = −12 and 4 + (−3) = 1, so x² + x − 12 = (x + 4)(x − 3).", ref: { lesson: "l1", note: "When c is negative" } }),
  q({ id: "f3", topic: "factorise", difficulty: 3, kind: "choice", prompt: "Factorise 2x² + 7x + 3.", options: ["(2x + 1)(x + 3)", "(2x + 3)(x + 1)", "(x + 7)(2x + 3)", "(2x − 1)(x − 3)"], answer: 0, hint: "Expand each option and check the middle term.", solution: "(2x + 1)(x + 3) = 2x² + 6x + x + 3 = 2x² + 7x + 3.", ref: { lesson: "l1", note: "When c is negative" } }),
  // solve
  q({ id: "s1", topic: "solve", difficulty: 1, kind: "choice", prompt: "Solve (x − 2)(x − 3) = 0.", options: ["x = 2 or x = 3", "x = −2 or x = −3", "x = 6", "x = 5"], answer: 0, hint: "If a product is 0, one of the brackets is 0.", solution: "x − 2 = 0 gives x = 2; x − 3 = 0 gives x = 3.", ref: { lesson: "l2", note: "The zero-product rule" } }),
  q({ id: "s2", topic: "solve", difficulty: 2, kind: "number", prompt: "x² − 4x = 0 has roots 0 and one other. What is the other root?", answer: 4, hint: "Take x out as a common factor.", solution: "x(x − 4) = 0, so x = 0 or x = 4.", ref: { lesson: "l2", note: "Rearrange to = 0 first" } }),
  q({ id: "s3", topic: "solve", difficulty: 3, kind: "number", prompt: "x² + x = 12. What is the positive root?", answer: 3, hint: "Rearrange to x² + x − 12 = 0 first.", solution: "x² + x − 12 = (x + 4)(x − 3) = 0, so x = −4 or x = 3. The positive root is 3.", ref: { lesson: "l2", note: "Rearrange to = 0 first" } }),
  // formula
  q({ id: "q1", topic: "formula", difficulty: 1, kind: "choice", prompt: "In 2x² − 3x − 5 = 0, what is b?", options: ["2", "−3", "3", "−5"], answer: 1, hint: "b is the number in front of x, sign included.", solution: "The equation is ax² + bx + c with a = 2, b = −3, c = −5.", ref: { lesson: "l3", note: "Reading a, b and c" } }),
  q({ id: "q2", topic: "formula", difficulty: 1, kind: "choice", prompt: "Which is the quadratic formula?", options: ["x = (−b ± √(b² − 4ac)) / 2a", "x = (b ± √(b² + 4ac)) / 2a", "x = −b / 2a", "x = (−b ± √(b² − 4ac)) / a"], answer: 0, hint: "The whole top is divided by 2a.", solution: "x = (−b ± √(b² − 4ac)) / 2a.", ref: { lesson: "l3", note: "The formula" } }),
  q({ id: "q3", topic: "formula", difficulty: 2, kind: "number", prompt: "Solve x² − 2x − 3 = 0 with the formula. What is the larger root?", answer: 3, hint: "a = 1, b = −2, c = −3. Start with b² − 4ac.", solution: "b² − 4ac = 4 + 12 = 16, so x = (2 ± 4) / 2, giving x = 3 or x = −1.", ref: { lesson: "l3", note: "Worked example" } }),
  q({ id: "q4", topic: "formula", difficulty: 2, kind: "number", prompt: "Solve 2x² − 3x − 5 = 0. What is the positive root?", answer: 2.5, hint: "b² − 4ac = 9 + 40.", solution: "x = (3 ± √49) / 4 = (3 ± 7) / 4, so x = 2.5 or x = −1.", ref: { lesson: "l3", note: "Worked example" } }),
  q({ id: "q5", topic: "formula", difficulty: 3, kind: "number", prompt: "Solve x² + 4x + 1 = 0. Give the larger root to 2 decimal places.", answer: -0.27, hint: "b² − 4ac = 16 − 4 = 12, and √12 ≈ 3.46.", solution: "x = (−4 ± √12) / 2 ≈ (−4 ± 3.46) / 2, so x ≈ −0.27 or x ≈ −3.73.", ref: { lesson: "l3", note: "Worked example" } }),
  // discriminant
  q({ id: "d1", topic: "discriminant", difficulty: 1, kind: "number", prompt: "Work out the discriminant of x² + 6x + 5.", answer: 16, hint: "D = b² − 4ac with a = 1, b = 6, c = 5.", solution: "D = 36 − 20 = 16.", ref: { lesson: "l4", note: "The part under the root" } }),
  q({ id: "d2", topic: "discriminant", difficulty: 1, kind: "choice", prompt: "If D < 0, how many real roots does the equation have?", options: ["None", "One", "Two", "It depends on a"], answer: 0, hint: "Think about the square root in the formula.", solution: "A negative number has no real square root, so there are no real roots.", ref: { lesson: "l4", note: "Three cases" } }),
  q({ id: "d3", topic: "discriminant", difficulty: 2, kind: "choice", prompt: "How many real roots does x² − 6x + 9 = 0 have?", options: ["None", "One (repeated)", "Two", "Infinitely many"], answer: 1, hint: "Work out D = b² − 4ac first.", solution: "D = 36 − 36 = 0, so there is one repeated root, x = 3.", ref: { lesson: "l4", note: "Three cases" } }),
  q({ id: "d4", topic: "discriminant", difficulty: 2, kind: "choice", prompt: "How many real roots does 2x² + 3x + 4 = 0 have?", options: ["None", "One", "Two", "Three"], answer: 0, hint: "D = 9 − 32.", solution: "D = 9 − 32 = −23 < 0, so there are no real roots.", ref: { lesson: "l4", note: "Why D < 0 has no real roots" } }),
  q({ id: "d5", topic: "discriminant", difficulty: 3, kind: "number", prompt: "For which value of k does x² + kx + 9 = 0 have exactly one root (k > 0)?", answer: 6, hint: "One root means D = 0, so k² − 36 = 0.", solution: "D = k² − 36 = 0 gives k = 6 (taking k > 0).", ref: { lesson: "l4", note: "Three cases" } }),
  // graphs
  q({ id: "g1", topic: "graphs", difficulty: 1, kind: "choice", prompt: "Does y = −2x² + 3 open up or down?", options: ["Up", "Down"], answer: 1, hint: "Look at the sign of a.", solution: "a = −2 is negative, so the parabola opens down.", ref: { lesson: "l5", note: "Shape of y = ax² + bx + c" } }),
  q({ id: "g2", topic: "graphs", difficulty: 2, kind: "number", prompt: "Find the x-coordinate of the vertex of y = x² − 6x + 2.", answer: 3, hint: "Use x = −b / 2a.", solution: "x = −(−6) / 2 = 3.", ref: { lesson: "l5", note: "The vertex" } }),
  q({ id: "g3", topic: "graphs", difficulty: 3, kind: "choice", prompt: "y = x² + 2x + 5. How many times does the graph cross the x-axis?", options: ["0", "1", "2"], answer: 0, hint: "Crossings are roots. Check the discriminant.", solution: "D = 4 − 20 = −16 < 0, so no real roots and the graph never crosses the x-axis.", ref: { lesson: "l5", note: "Roots on the graph" } }),
];

// AI-drafted questions, waiting for the teacher's approval.
export const SUGGESTED: (Question & { from: string })[] = [
  { id: "ai1", topic: "discriminant", difficulty: 1, kind: "choice", prompt: "If D > 0, how many real roots are there?", options: ["None", "One", "Two"], answer: 2, hint: "Look at the three cases on the slide.", solution: "D > 0 gives two different real roots.", ref: { lesson: "l4", note: "Three cases" }, from: "Lesson 4 slides, slide 3", source: "ai-approved" },
  { id: "ai2", topic: "discriminant", difficulty: 2, kind: "number", prompt: "Work out the discriminant of 3x² − 2x − 1.", answer: 16, hint: "a = 3, b = −2, c = −1.", solution: "D = 4 + 12 = 16.", ref: { lesson: "l4", note: "The part under the root" }, from: "Lesson 4 slides, slide 2", source: "ai-approved" },
  { id: "ai3", topic: "discriminant", difficulty: 3, kind: "choice", prompt: "For which k does x² + 4x + k = 0 have no real roots?", options: ["k < 4", "k = 4", "k > 4", "k > 0"], answer: 2, hint: "No real roots means D = 16 − 4k < 0.", solution: "16 − 4k < 0 gives k > 4.", ref: { lesson: "l4", note: "Why D < 0 has no real roots" }, from: "Lesson 4 slides, slide 5", source: "ai-approved" },
  { id: "ai4", topic: "formula", difficulty: 2, kind: "number", prompt: "Solve x² − x − 6 = 0. What is the positive root?", answer: 3, hint: "D = 1 + 24 = 25.", solution: "x = (1 ± 5) / 2, so x = 3 or x = −2.", ref: { lesson: "l3", note: "Worked example" }, from: "Lesson 3 slides, slide 7", source: "ai-approved" },
];

// ------------------------------------------------------------------ class roster (seeded)
export const CLASSMATES: { name: string; mastery: Record<TopicId, number> }[] = (() => {
  const names = ["Aistė K.", "Benas M.", "Dovilė R.", "Eglė S.", "Gabrielius P.", "Ieva L.", "Jonas V.", "Karolina D.",
    "Lukas B.", "Marija G.", "Nojus T.", "Austėja Č.", "Paulius J.", "Rugilė A.", "Simonas Ž.", "Ugnė N.",
    "Tomas K.", "Viltė P.", "Matas R.", "Gabija S.", "Dominykas L.", "Emilija V.", "Kajus M.", "Liepa D.", "Rokas B."];
  // deterministic pseudo-random so the demo looks the same every time
  let seed = 7;
  const rnd = () => ((seed = (seed * 9301 + 49297) % 233280) / 233280);
  const base: Record<TopicId, number> = { factorise: 0.8, solve: 0.75, formula: 0.64, discriminant: 0.56, graphs: 0.7 };
  return names.map((name) => {
    const skill = rnd() * 0.5 - 0.25;
    const m = {} as Record<TopicId, number>;
    for (const t of TOPICS) {
      m[t.id] = Math.max(0.08, Math.min(0.98, base[t.id] + skill + (rnd() - 0.5) * 0.3));
    }
    return { name, mastery: m };
  });
})();

export const CONSULTATION_SLOTS = ["Tue 15 Dec, 14:30", "Thu 17 Dec, 15:00", "Mon 21 Dec, 14:30", "Wed 23 Dec, 15:15"];
