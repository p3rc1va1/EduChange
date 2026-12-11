import sys
from docgen import Doc
from odf.text import P

TEAM = "Baha Celik  ·  Viktorija Stucyte  ·  Andrius Ivanov"
d = Doc("EduChange  ·  Project Phoenix  ·  Week 2 Deliverables (customer discovery)")
G = "#E6E6E6"


def lbl(title, sub=None):
    out = [("CellBold", title)]
    if sub:
        out.append(("SmallItalic", sub))
    return out


# ------------------------------------------------------------------ cover
d.page("Cover")
for _ in range(5):
    d.para("")
d.kicker("ISM University of Management and Economics  ·  Technology and Innovation Management")
d.d.text.addElement(P(stylename=d.s_title, text="Project Phoenix"))
d.d.text.addElement(P(stylename=d.s_subtitle, text="Week 2 Deliverables: Customer Discovery, Canvases and Personas"))
d.para("")
d.para("Team EduChange: " + TEAM, d.s_body_left)
d.para("Version 0.2  ·  11 December 2026", d.s_body_left)
d.para("")
d.table([16.8], [
    ["Summary"],
    [["In Week 1 we described EduChange as an AI-powered, gamified platform that could replace parts of "
      "traditional high school teaching. In Week 2 we surveyed **25 teachers** and **93 students**.",
      "Teachers strongly support the idea, mainly for **automatic grading** and **adaptive tasks**. "
      "Students, however, want EduChange **next to** their regular lessons, not instead of them. Only 15% "
      "would use it as their main way of learning.",
      "We therefore reposition EduChange as an **additional learning platform attached to each student’s own "
      "classes**. Students learn individually from their teacher’s materials and recorded lessons, do homework "
      "and tests there, and can request extra one-to-one time with the teacher. The canvases in this "
      "document are revised to match."]],
])
d.table([1.2, 15.6], [
    ["#", "Contents"],
    ["0", "Evidence base: how we gathered evidence and what we found"],
    ["1", "Lean Canvas v0.2 and Value Proposition Canvases"],
    ["2", "Personas and Jobs-to-be-Done statements"],
    ["3", "Revised Problem Statement and Business Model Canvas v0.2"],
    ["A", "Appendix: survey results"],
], first_col_bold=True)

# ------------------------------------------------------------------ 0. evidence
d.page("Portrait")
d.kicker("Section 0")
d.h1("Evidence Base")
d.h2("How we gathered evidence")
d.table([3.6, 6.6, 6.6], [
    ["", "Teacher survey", "Student survey"],
    ["Respondents", "25 high school teachers", "93 students, grades 8–12"],
    ["When and how", "Online questionnaire in Lithuanian, 7–8 December 2026", "Online questionnaire in Lithuanian, 7–8 December 2026"],
    ["Topics", "Difficulty of differentiation, daily challenges, satisfaction with digital tools, most useful features, willingness to pilot",
     "Fit of lesson pace, learning difficulties, tools used when stuck, most attractive features, how they would use the platform"],
    ["Sampling", {"text": "Convenience samples through the team’s school and personal networks", "span": 2}],
], first_col_bold=True)
d.para("**Limits.** Small, non-random samples and self-reported answers: what people say they would do is not what they "
       "will do. We have not yet heard from **buyers** (school leaders, municipalities) or **parents**, and we did not ask "
       "about price. The findings are directional; Section 3 lists the claims that still need testing.")

d.h2("Key findings: observed, inferred, decided")
d.table([5.4, 5.6, 5.8], [
    ["What we observed", "What we infer", "What we decided"],
    ["Only **15%** of students would use the platform as their main way of learning. **35%** would use it as a supplement and **34%** want to try it first.",
     "Students do not want school replaced. They want extra help that fits around it, and they need to try it before committing.",
     "**Pivot:** EduChange becomes an additional platform attached to the student’s own classes. Adoption starts with a free pilot."],
    ["**81%** of students already use ChatGPT or other AI tools when stuck; only 14% use online learning platforms.",
     "The habit of asking AI already exists, but it happens outside the teacher’s view and is not aligned to the course.",
     "AI assistant that answers **from the teacher’s own materials** and shows the teacher which topics students ask about."],
    ["**80%** of teachers lack time for individual work; **64%** want automatic grading, **60%** adaptive tasks.",
     "Teachers will adopt a tool that gives back time, not one that adds work.",
     "Auto-graded tests and adaptive assignments are core features. Setting up must be possible by uploading existing material."],
    ["**72%** of teachers say current digital tools mostly or fully meet their needs.",
     "Teachers are not looking to replace their tools. This contradicts our Week 1 assumption of strong dissatisfaction.",
     "Position as an add-on that works alongside e-diaries and existing platforms; plan integrations."],
    ["**51%** of students want games and challenges, but only **16%** of teachers rate gamification as useful.",
     "Gamification drives student use, while teachers care about learning results.",
     "Keep gamification on the student side; on the teacher side, show progress and results."],
    ["Students’ top difficulties: workload and stress (**65%**), hard-to-understand topics (**62%**), low motivation (**53%**).",
     "The biggest student need is **understanding and relief**, more than speed.",
     "Primary persona is the overwhelmed student (Emma). Short, adaptive steps and on-demand explanations."],
])
d.note("Surprise: we expected students to welcome a platform that replaces parts of school. Instead, the largest group "
       "wants an addition, and a third are undecided.")

# ------------------------------------------------------------------ 1. lean canvas (landscape)
d.page("Landscape")
d.kicker("Section 1  ·  Deliverable 1")
d.h1("Lean Canvas v0.2")
d.para("Revised after customer discovery. Entries marked † changed from the Week 1 version.", d.s_small_i)
W = [5.3] * 5
d.table(W, [
    [{"text": lbl("Problem") + [
        "1. A single class pace does not fit every student: only 18% say it usually fits, and 62% find some topics hard to understand.",
        "2. † Self-study after class happens in tools that are not linked to the teacher (81% use ChatGPT), so nobody sees gaps until a test.",
        "3. Teachers lack time for individual work (80%) and for teaching mixed-ability classes (80%)."]},
     {"text": lbl("Solution †") + [
        "1. A class space with the teacher’s materials and recorded lessons, for self-paced study.",
        "2. An AI study assistant that answers only from the class material.",
        "3. Adaptive, gamified homework and tests with automatic grading.",
        "4. Knowledge-gap alerts for the teacher and a “request 1-on-1 time” button."]},
     {"text": lbl("Unique Value Proposition †") + [
        "**Learn your own teacher’s course at your own pace, with an AI tutor that knows your curriculum and a teacher who sees when you need help.**",
        "An addition to regular school, not a replacement. For teachers: grading and differentiation done automatically."]},
     {"text": lbl("Unfair Advantage") + [
        "Teacher-curated content for each class, plus a learning-data loop showing what each class struggles with.",
        "Curriculum alignment in Lithuanian, and early pilot relationships with schools. Still to be built through pilots."]},
     {"text": lbl("Customer Segments") + [
        "**Users:** gymnasium students in grades 9–12; their subject teachers.",
        "**Buyers:** school leaders (private gymnasiums first, then municipal schools via municipalities).",
        "† **Individual:** students and parents (B2C plan)."]}],
    [{"text": lbl("Existing Alternatives") + [
        "ChatGPT and AI tools (81%), YouTube (47%), teachers, friends and parents (45%), textbooks (40%), private tutors (26%, €15–40/h), school e-diaries and platforms."]},
     {"text": lbl("Key Metrics †") + [
        "• Weekly active students per class (target ≥ 60%)",
        "• Homework completed on the platform",
        "• Teacher time saved per week",
        "• AI answers rated helpful",
        "• 1-on-1 requests per class",
        "• Pilot-to-paid conversion"]},
     {"text": lbl("High-Level Concept †") + [
        "“Your class’s own Khan Academy, with Duolingo-style practice and your teacher in the loop.”"]},
     {"text": lbl("Channels") + [
        "Free pilot semester through teacher networks; direct sales to school leaders; municipal education departments; EdTech events; student word of mouth; parents through school communication."]},
     {"text": lbl("Early Adopters †") + [
        "Mathematics and science teachers who said “definitely yes” to a pilot (64%). Students preparing for matura exams. Innovation-oriented private gymnasiums."]}],
    [{"text": lbl("Cost Structure") + [
        "First-year budget about €300k: 50% technology and design (AI, engineering, UX, cloud); 20% educational content and curriculum validation; "
        "15% management, operations, support and legal; 7% marketing and sales; 8% risk and compliance (3% data protection, 5% contingency).",
        "† Variable cost: LLM usage per active student."], "span": 2},
     {"text": lbl("Revenue Streams †") + [
        "• **School licence:** €60 per student per year with volume discounts, after a free pilot semester (B2B).",
        "• **Student Plus:** individual plan at a proposed €9.99/month, replacing the earlier €300/month. Must be cheaper than one tutoring hour (B2C).",
        "• **1-on-1 sessions:** in licensed schools, requests go into the teacher’s consultation hours. Individual users can book verified teachers (about €20–30/h, 15% platform fee)."],
      "span": 3}],
], header=False, shade_header=False, heights=["6.1cm", "4.0cm", None])

# ------------------------------------------------------------------ VPC helper
def vpc(title, segment, value_prop, products, relievers, creators, jobs, pains, gains, fit):
    d.page("Landscape")
    d.h1(title)
    d.rich(d.s_small, f"**Customer segment:** {segment}     **Value proposition:** {value_prop}")
    d.table([4.4, 4.45, 4.4, 4.4, 4.45, 4.4], [
        [{"text": "Value map: what EduChange offers", "span": 3}, {"text": "Customer profile: what the customer needs", "span": 3}],
        [{"text": lbl("Products and services"), "shade": "#F2F2F2"}, {"text": lbl("Pain relievers"), "shade": "#F2F2F2"},
         {"text": lbl("Gain creators"), "shade": "#F2F2F2"}, {"text": lbl("Customer jobs"), "shade": "#F2F2F2"},
         {"text": lbl("Pains"), "shade": "#F2F2F2"}, {"text": lbl("Gains"), "shade": "#F2F2F2"}],
        [["• " + x for x in products], ["• " + x for x in relievers], ["• " + x for x in creators],
         ["• " + x for x in jobs], ["• " + x for x in pains], ["• " + x for x in gains]],
    ], heights=[None, None, "6.2cm"], padding="0.1cm")
    d.h3("Fit: from finding to design choice")
    d.table([8.8, 8.9, 8.8], [["Customer finding", "Design choice", "Why it matters"]] + fit, padding="0.08cm")


vpc("Value Proposition Canvas: Students (primary)",
    "High school students, grades 9–12 (personas Emma and Lucas)",
    "learn your teacher’s course at your own pace, with explanations when you need them and visible progress.",
    ["Class library: teacher’s materials and recorded lessons",
     "AI study assistant grounded in class content",
     "Adaptive homework and tests with instant feedback",
     "Gamification: XP, levels, streaks, class challenges",
     "Personal progress and statistics dashboard",
     "Matura exam-practice mode",
     "“Request 1-on-1 time” with the teacher"],
    ["Replay the lesson or ask the AI when a topic is unclear, without waiting for the next class",
     "Big tasks broken into short adaptive steps, so there is less overload",
     "Answers based on the teacher’s material, so they match what will be tested",
     "Early gap detection, so help arrives before the test",
     "Ask for individual help privately, without asking in front of the class"],
    ["Study when and where it suits you, at your own speed",
     "Challenges and streaks make practice feel like progress",
     "Stats show improvement over time",
     "Matura-style practice builds exam confidence",
     "Tasks matched to your level"],
    ["Understand topics I did not get in class",
     "Finish homework and prepare for tests",
     "Prepare for matura exams",
     "Manage my own study time",
     "(Emotional) Feel confident, less stressed",
     "(Social) Not look slow in front of the class"],
    ["Heavy workload and stress (65%)",
     "Some topics are hard to understand (62%)",
     "Low motivation (53%), boring lessons (44%)",
     "Pace depends on subject (60%) or is too fast (19%)",
     "Little individual attention (20%)",
     "ChatGPT answers may not match what the teacher expects",
     "Tutors are expensive (€15–40/h)"],
    ["Learn at my own pace (52%)",
     "Interactive tasks, games, challenges (51%)",
     "AI explaining unclear topics (44%)",
     "Exam preparation (41%)",
     "Tasks matched to my level (39%)",
     "Learn anytime, anywhere (26%)"],
    [["81% use ChatGPT when stuck, but its answers are not linked to their class.",
      "AI assistant that answers only from the teacher’s uploaded materials and cites the lesson.",
      "Builds on an existing habit; answers are trusted and teacher-aligned."],
     ["Only 15% want the platform as their main way of learning.",
      "EduChange is organised around the student’s existing classes and homework, not a separate curriculum.",
      "Fits into school instead of competing with it."],
     ["62% find some topics hard and 65% feel stressed.",
      "Adaptive practice in short steps, with gap alerts sent to the teacher.",
      "Turns hidden gaps into early, targeted help."]])

vpc("Value Proposition Canvas: Schools and Teachers",
    "Subject teachers (persona Laura) and school leaders as buyers",
    "give every student individual practice and feedback without extra grading time, and see gaps before tests do.",
    ["Teacher dashboard with class and student analytics",
     "Test builder with AI-suggested questions from own material",
     "Automatic grading and feedback",
     "Adaptive assignment engine",
     "Knowledge-gap alerts",
     "Upload of slides, PDFs, recorded lessons",
     "1-on-1 request scheduling",
     "School-level reports; EU-hosted, GDPR-compliant"],
    ["Automatic grading gives back hours each week",
     "Adaptive tasks handle mixed abilities automatically",
     "Gap alerts flag who needs help, and on what",
     "Works alongside the existing e-diary and tools",
     "Set up by uploading material you already have",
     "Teacher approves every AI-generated question"],
    ["Evidence for parent meetings and reports",
     "More time for the students who need it",
     "Measurable progress for school leadership",
     "Reputation as a modern, innovative school"],
    ["Cover the curriculum with a mixed-ability class",
     "Assess work and give feedback",
     "Spot struggling students early",
     "Differentiate tasks",
     "Report progress to parents and leadership",
     "(Leader) Improve results within budget"],
    ["No time for individual work (80%)",
     "Mixed abilities and paces (80%)",
     "Low student motivation (48%)",
     "Administrative workload (24%)",
     "Hard to monitor individual progress (24%)",
     "Learning new tools takes time; GDPR worries"],
    ["Automatic grading and feedback (64%)",
     "Tasks adapted to each student (60%)",
     "Curriculum content in one platform (56%)",
     "Progress tracking (32%)",
     "Gap identification (32%)",
     "Better results, less burnout"],
    [["80% of teachers lack time for individual work.",
      "Auto-grading and adaptive assignments are core features, not add-ons.",
      "The platform has to save time before it asks for any."],
     ["72% are mostly satisfied with current digital tools.",
      "EduChange works alongside existing tools and e-diaries; integrations are on the roadmap.",
      "Lowers switching resistance."],
     ["Only 16% of teachers value gamification.",
      "Gamification stays on the student side; teachers see learning progress.",
      "Each user sees what matters to them."]])

# ------------------------------------------------------------------ 2. personas
def persona(name, tag, primary, rows, quote, jtbd, evidence):
    d.page("Portrait")
    d.kicker("Section 2  ·  Deliverable 2" + ("  ·  Primary persona" if primary else ""))
    d.h1(f"{name}: {tag}")
    d.quote(quote)
    d.table([3.6, 13.2], [["Profile", ""]] + rows, first_col_bold=True)
    d.h2("Jobs-to-be-Done")
    d.table([2.6, 14.2], [["Type", "When …, I want to …, so I can …"]] + jtbd, first_col_bold=True)
    d.rich(d.s_small, "**Evidence behind this persona:** " + evidence)


d.page("Portrait")
d.kicker("Section 2  ·  Deliverable 2")
d.h1("Personas and Jobs-to-be-Done")
d.para("The three personas are composites built from the survey answers. Their names, ages and "
       "quotes are illustrative; the pains and needs come from the data cited under each persona. "
       "Two are student personas (users) and one is a teacher persona (user and gatekeeper). Buyers (school "
       "leaders, parents) appear in the Value Proposition and Business Model Canvases.")
d.table([3.2, 4.6, 4.6, 4.4], [
    ["", "Emma", "Lucas", "Laura"],
    ["Who", "Overwhelmed student, grade 10", "Disengaged digital learner, grade 11", "Time-constrained mathematics teacher"],
    ["Core need", "Understand hard topics without extra stress", "Interactive, trackable, digital learning", "Differentiate and assess without extra hours"],
    ["Top pain", "Workload, stress, topics she doesn’t get", "Boring lessons, little digital learning", "No time for individual work"],
    ["Key feature", "Lesson replays and AI explanations, adaptive steps", "Gamification and personal statistics", "Auto-grading, adaptive tasks, gap alerts"],
    ["Segment size in survey", "65% stress, 62% hard topics", "51% want games, 81% use AI tools", "80% lack time, 64% want auto-grading"],
], first_col_bold=True)
d.para("**Primary persona: Emma.** Her pains (workload, stress and hard topics) are the most common answers in "
       "the student survey, and she is the student a supplementary platform helps most. Laura is the gatekeeper: "
       "without her uploading material, Emma has nothing to learn from. Lucas drives daily engagement.")

persona("Emma", "the overwhelmed student", True, [
    ["Age, grade", "16, grade 10 at a city gymnasium"],
    ["Situation", "Good at languages but falls behind in mathematics and physics. After school she spends evenings on homework she does not fully understand."],
    ["Goals", "Understand the material, keep her grades up, feel less stressed before tests."],
    ["Pains", "Heavy workload and stress. Hard topics. Does not like asking in front of the class. Lessons in some subjects move too fast."],
    ["Current workaround", "Asks ChatGPT and watches YouTube, but is never sure the explanation matches what the teacher wants. Her parents are considering a tutor."],
    ["What EduChange gives her", "Replays of her teacher’s lessons, an AI assistant that explains in small steps from class material, adaptive practice, and a private way to request extra time with the teacher."],
], "“I don’t want more school. I just want to understand what we did in class, at my own speed, before the test.”", [
    ["Functional", "When I don’t understand a topic from today’s lesson, I want to go over it again with explanations based on my teacher’s material, so I can do the homework without guessing."],
    ["Functional", "When a test is coming, I want to see which topics I am weakest in and practise exactly those, so I can use my limited time well."],
    ["Emotional", "When I feel overloaded, I want my work broken into small, achievable steps, so I can feel in control instead of stressed."],
    ["Social", "When I need extra help, I want to ask my teacher privately, so I can get support without feeling slow in front of classmates."],
], "workload and stress 65%; hard-to-understand topics 62%; lesson pace depends on subject 60% or too fast 19%; "
   "uses ChatGPT 81% and YouTube 47%; 35% want the platform as a supplement to lessons.")

persona("Lucas", "the disengaged digital learner", False, [
    ["Age, grade", "17, grade 11"],
    ["Situation", "Spends a lot of time online and learns quickly from videos and apps. Finds traditional lessons slow and paper-based, and switches off in class."],
    ["Goals", "Learn in a way that feels modern and interactive; see his own progress in numbers; prepare for matura without wasting time."],
    ["Pains", "Boring, non-interactive lessons. Little digital learning at school. No clear picture of how he is doing until grades arrive."],
    ["Current workaround", "YouTube, ChatGPT and learning apps outside school. Motivation depends on the subject."],
    ["What EduChange gives him", "Gamified practice (XP, streaks, class challenges), a personal statistics dashboard, mobile access at any time, and exam-practice mode."],
], "“If school worked like the apps I actually use, with levels, streaks and stats, I’d practise every day.”", [
    ["Functional", "When I study on my own, I want interactive tasks that adapt to my level, so I can move fast through what I know and focus on what I don’t."],
    ["Functional", "When I check my progress, I want clear statistics per topic, so I can decide what to practise next for the matura."],
    ["Emotional", "When I practise, I want quick feedback and visible rewards, so I can stay motivated instead of bored."],
    ["Social", "When my class has a challenge, I want to compare progress with friends, so I can feel part of something rather than just doing homework."],
], "games and challenges 51%; boring lessons 44%; low motivation 53%; AI tools 81%; learning anytime and anywhere 26%. "
   "**Inferred, not yet measured:** demand for personal statistics. Only about 1% of students mentioned feedback on progress unprompted, so this needs testing.")

persona("Laura", "the time-constrained teacher", False, [
    ["Age, role", "44, mathematics teacher at a public gymnasium, 18 years of experience; about 110 students in four classes"],
    ["Situation", "Committed to her students but spends evenings grading. Knows some students are lost and others bored, but cannot prepare individual tasks for each."],
    ["Goals", "Cover the curriculum, help struggling students in time, and stop grading taking over her evenings."],
    ["Pains", "No time for individual work. Mixed abilities in one class. Low motivation. Gaps are discovered only at tests. New tools take time to learn."],
    ["Current workaround", "Same worksheet for everyone, manual grading, consultation hours that only a few students use, and the school e-diary for homework."],
    ["What EduChange gives her", "Upload existing material once; AI suggests questions she approves; tests are graded automatically; tasks adapt by student; a dashboard flags gaps and 1-on-1 requests."],
], "“I know who is struggling only after the test. I need to see it earlier, and I need my evenings back.”", [
    ["Functional", "When I prepare homework for a mixed-ability class, I want tasks to adapt to each student automatically, so I can differentiate without writing three versions."],
    ["Functional", "When students hand in tests, I want them graded with feedback automatically, so I can spend that time helping students instead."],
    ["Functional", "When a student starts falling behind, I want to be alerted on which topic, so I can intervene before the test."],
    ["Emotional", "When I adopt a new tool, I want it to work with what I already use, so I can stay in control and avoid extra work."],
], "lack of time for individual work 80%; mixed abilities 80%; difficulty differentiating very often or often 68%; "
   "wants auto-grading 64%, adaptive tasks 60%, integrated curriculum content 56%; 88% would pilot; but 72% are satisfied with current tools.")

# ------------------------------------------------------------------ 3. problem statement + BMC
d.page("Portrait")
d.kicker("Section 3  ·  Deliverable 3")
d.h1("Revised Problem Statement")
d.h3("Week 1 version")
d.quote("Limited efficiency, innovation and technological adoption in high school education: a common pace leaves "
        "some students behind and others insufficiently challenged, and teachers struggle to personalise instruction. "
        "EduChange can offer personalised self-learning that replaces parts of traditional school.")
d.h3("Revised version (v0.2)")
d.quote("**High school students (grades 9–12) struggle to keep up with a single classroom pace in some subjects. "
        "When they study alone after class, they rely on tools (ChatGPT, YouTube, paid tutors) that are not linked "
        "to what their teacher taught and will assess. Their teachers, who lack time for individual work, find gaps "
        "only when tests reveal them. The result is stress, hidden knowledge gaps and lost teacher time. Students want "
        "help alongside their regular lessons, not instead of them.**")
d.h2("What changed and why")
d.table([3.4, 6.4, 7.0], [
    ["Element", "Week 1", "Week 2 (after discovery)"],
    ["User", "Teachers and students, grades 8–12, in general", "Students in grades 9–12 who struggle with pace and study alone after class; their subject teachers"],
    ["Problem", "Low efficiency and innovation in education", "Self-study is disconnected from the teacher, so gaps stay hidden; teachers lack time"],
    ["Role of platform", "Replace parts of traditional school", "Additional platform attached to the student’s own classes"],
    ["Teacher role", "Oversight of an AI-led process", "Content owner and supporter; AI saves their time"],
    ["Revenue", "€60/student/year; €300/month individual", "€60/student/year after free pilot; €9.99/month Student Plus; 1-on-1 sessions"],
], first_col_bold=True)
d.h2("Claims that still need testing")
d.bullets([
    "Students will use a teacher-linked AI assistant **in addition to** ChatGPT, rather than ignore it.",
    "Teachers will upload and maintain their material because the time saved is greater than the time spent.",
    "School leaders or municipalities will pay €60 per student per year for a supplementary tool.",
    "Students or parents will pay for Student Plus or for 1-on-1 sessions.",
    "AI explanations and questions in Lithuanian are accurate enough after teacher review.",
])

d.page("Landscape")
d.kicker("Section 3  ·  Deliverable 3")
d.h1("Business Model Canvas v0.2")
d.para("Entries marked † changed from the Week 1 business model.", d.s_small_i)
d.table([5.3] * 5, [
    [{"text": lbl("Key Partners") + [
        "• Pilot gymnasiums and their teachers",
        "• Municipal education departments",
        "• National Agency for Education (curriculum alignment)",
        "• † E-diary and platform providers (integration)",
        "• LLM and EU cloud providers",
        "• ISM and teacher networks",
        "• † Verified tutors (B2C sessions)"], "rowspan": 2},
     {"text": lbl("Key Activities") + [
        "• Platform and AI development",
        "• Curriculum alignment and content quality checks",
        "• † Teacher onboarding: upload-first setup",
        "• School pilots and sales",
        "• Data protection and AI safety"]},
     {"text": lbl("Value Propositions †") + [
        "**Students:** learn your own teacher’s course at your own pace, with an AI tutor grounded in class material, gamified practice, progress stats and extra 1-on-1 time.",
        "**Teachers:** automatic grading, adaptive tasks and early gap alerts. Less grading, more helping.",
        "**Schools:** measurable progress and a modern image, through a GDPR-safe addition that fits the existing timetable."], "rowspan": 2},
     {"text": lbl("Customer Relationships") + [
        "• † Free pilot semester with hands-on onboarding",
        "• Teacher training and ambassador community",
        "• School success manager for licences",
        "• Self-service and in-app AI help for students",
        "• Class challenges and streaks"]},
     {"text": lbl("Customer Segments") + [
        "**Users:** students grades 9–12 (Emma, Lucas); subject teachers (Laura).",
        "**Buyers:** private gymnasiums (first), municipal schools through municipalities.",
        "† **Individual:** students and parents (B2C).",
        "Multi-sided: teachers supply the content students use."], "rowspan": 2}],
    [{"text": lbl("Key Resources") + [
        "• AI and software engineers, UX designers",
        "• LLM infrastructure (EU hosted)",
        "• † Teacher-curated class content",
        "• Learning data and analytics",
        "• Education advisors; trust of schools"]},
     {"text": lbl("Channels") + [
        "• Teacher networks and conferences",
        "• Direct sales to school leaders",
        "• Municipal education departments",
        "• Web and mobile app",
        "• Student word of mouth and social media",
        "• Parents through school communication"]}],
    [{"text": lbl("Cost Structure") + [
        "About €300k first year: technology and design 50%, educational content 20%, management, operations and legal 15%, "
        "marketing and sales 7%, risk and compliance 8%. † Variable LLM cost per active student; teacher onboarding time in pilots."], "span": 2},
     {"text": lbl("Revenue Streams †") + [
        "School licence €60 per student per year with volume discounts, after a free pilot semester. "
        "Student Plus €9.99/month (proposed). 1-on-1 sessions with verified teachers, 15% platform fee. In licensed schools, 1-on-1 requests are included."],
      "span": 3}],
], header=False, shade_header=False, heights=["7.0cm", "4.1cm", None])

# ------------------------------------------------------------------ appendix
d.page("Portrait")
d.kicker("Appendix")
d.h1("Survey Results")
d.para("Multi-select questions, so percentages do not add up to 100%. Question wording translated from Lithuanian.", d.s_small_i)


def res(title, rows, n):
    d.h3(f"{title}  (n = {n})")
    d.table([12.8, 2.0, 2.0], [["Answer", "Count", "Share"]] +
            [[a, {"text": str(c), "style": d.s_cellc}, {"text": f"{100*c/n:.0f}%", "style": d.s_cellc}] for a, c in rows], padding="0.05cm")


T, S = 25, 93
res("Teachers: biggest daily challenges", [("Lack of time for individual work with students", 20), ("Different student abilities and learning pace", 20),
    ("Low student motivation and engagement", 12), ("Heavy administrative workload", 6), ("Difficult to monitor individual progress", 6)], T)
res("Teachers: most useful platform features", [("Automatic grading and feedback", 16), ("Automatic adaptation of tasks to student ability", 15),
    ("Curriculum-aligned content in one platform", 14), ("Individual progress monitoring", 8), ("Identification of knowledge gaps", 8),
    ("Interactive, gamified learning", 4)], T)
res("Teachers: would you pilot an AI platform with individual pace and teacher monitoring?", [("Definitely yes", 16), ("Probably yes", 6), ("Not sure", 2), ("Probably not", 1)], T)
res("Teachers: how well do current digital tools meet your needs?", [("Fully", 3), ("Mostly", 15), ("Neither", 5), ("Mostly not", 1), ("Not at all", 1)], T)
res("Students: does the lesson pace fit your needs?", [("Depends on the subject", 56), ("Usually too fast", 18), ("Usually fits", 17), ("Usually too slow", 2)], S)
res("Students: biggest learning difficulties", [("Heavy workload and stress", 60), ("Some topics are hard to understand", 58), ("Lack of motivation", 49),
    ("Boring or uninteresting lessons", 41), ("Lack of individual attention from teacher", 19), ("Cannot learn at my own pace", 12), ("No significant difficulties", 8)], S)
res("Students: tools used when a topic is unclear", [("ChatGPT or other AI tools", 75), ("YouTube and other video lessons", 44), ("Help from teachers, friends or parents", 42),
    ("Textbooks and extra literature", 37), ("Private tutors", 24), ("Online learning platforms", 13), ("None", 3)], S)
res("Students: most attractive features", [("Learning at my own pace", 48), ("Interactive tasks, games and challenges", 47), ("AI assistant explaining unclear topics", 41),
    ("Exam preparation", 38), ("Tasks adapted to my level", 36), ("Learning anytime, anywhere", 24)], S)
res("Students: how would you use such a platform if free?", [("As an additional tool next to regular lessons", 33), ("Not sure, would like to try first", 32),
    ("As the main way of learning, with teacher supervision", 14), ("Instead of some regular lessons", 10), ("Would not use it", 4)], S)

out = sys.argv[1]
d.save(out)
print("saved", out)
