import sys
from docgen import Doc
from odf.text import P

TEAM = "Baha Celik  ·  Viktorija Stucyte  ·  Andrius Ivanov"
doc = Doc("EduChange  ·  Project Phoenix  ·  Week 1 Deliverables (updated after customer discovery)")
d = doc

# ------------------------------------------------------------------ cover
d.page("Cover")
for _ in range(6):
    d.para("")
d.kicker("ISM University of Management and Economics  ·  Technology and Innovation Management")
d.d.text.addElement(P(stylename=d.s_title, text="Project Phoenix"))
d.d.text.addElement(P(stylename=d.s_subtitle, text="Week 1 Deliverables: Problem, Stakeholders and Business Idea Canvas"))
d.para("")
d.para("Team EduChange: " + TEAM, d.s_body_left)
d.para("Version 1.1  ·  11 December 2026", d.s_body_left)
d.para("")
d.table([16.8], [
    ["About this version"],
    [["Version 1.0 of these deliverables was submitted as three slides on 27 November 2026. At that point "
      "every statement was an untested hypothesis, and the concept was a platform that could "
      "**replace** parts of traditional high school teaching.",
      "This version 1.1 keeps the same three deliverables, rewritten as a single document and updated "
      "with what we learned from our surveys of **25 teachers** and **93 students** (7–8 December 2026). "
      "The main change: students told us they want EduChange as an **additional learning space next to "
      "regular lessons**, not as a replacement for school. Where wording changed, a short note marks it."]],
])
d.table([1.2, 15.6], [
    ["#", "Contents"],
    ["1", "Problem Narrative (context, pain, current alternatives)"],
    ["2", "Stakeholder Map and Top 10 Assumptions (desirability, viability, feasibility)"],
    ["3", "Business Idea Canvas v0.1"],
], first_col_bold=True)

# ------------------------------------------------------------------ 1. problem narrative (one page)
d.page("Portrait")
d.kicker("Deliverable 1")
d.h1("Problem Narrative")
d.rich(d.s_body, "**Scope.** High school (gymnasium) students in grades 9–12 and their subject teachers. "
       "Initial market: Lithuania, where our survey respondents are.")

d.h2("Context")
d.para("High school teaching is still organised around a single pace. One teacher takes a class of 20–30 "
       "students through the national curriculum, using shared textbooks, worksheets and tests. Inside "
       "that class, students differ a lot in prior knowledge, learning speed and motivation. The "
       "pressure grows towards the end of school, when national matura exams decide university entry. "
       "Most of what a student learns after school happens outside the teacher’s view.")

d.h2("Pain")
d.para("For **students**, the single pace means that in some subjects they fall behind and in others "
       "they wait. When a topic is unclear in class there is rarely time to ask, so gaps build up quietly "
       "until a test shows them. Homework then turns into stress rather than practice, and many "
       "students say they lose motivation and find lessons boring.")
d.para("For **teachers**, the problem is time. They know their students learn differently, but with one "
       "teacher for many students they cannot prepare individual tasks, grade everything quickly "
       "or spot each student’s gaps early. Individual help depends on the teacher’s spare time and "
       "on the student being willing to ask.")
d.para("**Why it matters:** undetected gaps add up from grade to grade and turn into weaker exam "
       "results, higher stress and lower motivation. Families who can afford it pay private tutors; "
       "families who cannot are left behind.")

d.h2("Current alternatives")
d.para("Students already find their own ways around the problem, but none of them is connected to "
       "what their own teacher taught or assigned:")
d.bullets([
    "**General AI chatbots** (e.g. ChatGPT) and **YouTube videos**: free and available at any time, but not aligned "
    "to the class curriculum. They can give wrong or over-complete answers, and the teacher never sees them.",
    "**Help from teachers, friends or parents** and **textbooks**: trusted, but limited by time and availability.",
    "**Private tutors**: personal and effective, but costly (about €15–40 per hour in Lithuania).",
    "**School digital platforms and e-diaries**: good for grades and homework administration, but rarely adaptive, "
    "gamified or able to explain a topic to a single student.",
])

d.h2("Opportunity")
d.rich(d.s_body, "A **supplementary**, AI-supported learning space attached to the student’s own classes. Each "
       "teacher’s materials and recorded lessons become a personal, self-paced library. Students can "
       "ask an AI assistant that only answers from that material, practise adaptive and gamified "
       "homework and tests, follow their own progress, and request extra one-to-one time with the "
       "teacher. Teachers get automatic grading and early warnings about knowledge gaps.")
d.note("Updated in v1.1: in v1.0 the opportunity was “personalised self-learning that can replace parts of "
       "traditional schooling”. Our survey shows only 15% of students want such a platform as their main "
       "way of learning, so we reframed it as an additional platform next to regular school.")

# ------------------------------------------------------------------ 2. stakeholders
d.page()
d.kicker("Deliverable 2")
d.h1("Stakeholder Map and Top 10 Assumptions")
d.h2("2.1  Stakeholder map")
d.para("The people who use EduChange are not the people who pay for it. Students and teachers use it "
       "every day. School leaders, school owners (municipalities, or the founders of private schools) "
       "and, for premium features, parents decide whether it is paid for. The map below groups "
       "stakeholders by their role and by how much influence they have on adoption.")

d.table([4.1, 6.35, 6.35], [
    ["", "High interest in the outcome", "Lower direct interest"],
    [{"text": "High influence on adoption", "style": d.s_cellb},
     ["**Teachers**: primary users and gatekeepers. Nothing reaches students without them.",
      "**School leaders (directors, deputies)**: buyers and decision-makers.",
      "**Private gymnasiums**: early buyers with their own budgets."],
     ["**Municipalities**: own most public schools and fund their budgets.",
      "**Ministry of Education, Science and Sport, National Agency for Education**: curriculum, exams, digital policy.",
      "**Data protection authority**: GDPR compliance for minors’ data."]],
    [{"text": "Lower influence on adoption", "style": d.s_cellb},
     ["**Students (grades 9–12)**: primary users. Adoption depends on their daily use.",
      "**Parents**: influencers, and payers for individual or premium plans."],
     ["**Private tutors**: alternative and possible marketplace partners.",
      "**Existing platforms and e-diaries**: competitors or integration partners.",
      "**Software and AI engineers, content experts**: enablers."]],
], first_col_bold=True)

d.table([3.6, 3.0, 5.1, 5.1], [
    ["Stakeholder", "Role", "What they want", "What they fear"],
    ["Students", "User", "Understand difficult topics at their own pace; less stress; exam readiness",
     "More workload, another app to learn, being monitored"],
    ["Teachers", "User / gatekeeper", "Time saved on grading and differentiation; see who needs help",
     "Extra work to set it up; loss of control; AI errors"],
    ["School leaders", "Buyer", "Better results, modern reputation, measurable value for budget",
     "Cost without proof; staff resistance; GDPR risk"],
    ["Municipalities, Ministry", "Funder / regulator", "Curriculum alignment, equal access, digital transformation goals",
     "Fragmented tools; procurement risk"],
    ["Parents", "Influencer / B2C payer", "Visible progress; cheaper than tutoring",
     "Screen time; paying for something that is not used"],
    ["Engineers, content experts", "Enabler", "Clear content model and data access",
     "Unclear scope; LLM quality in Lithuanian"],
], first_col_bold=True)

d.page()
d.h2("2.2  Top 10 assumptions")
d.para("D = desirability, V = viability, F = feasibility. **Evidence** shows what our surveys "
       "(teachers n = 25, students n = 93) say so far. Survey answers are self-reported, so "
       "“supported” means supported by what people say, not by observed behaviour.")
A = [
    ["1", "D", "Students struggle with a single classroom pace and want to learn at their own pace.",
     "**Supported.** Only 18% say the pace usually fits; 60% say it depends on the subject; 19% say it is usually too fast. "
     "52% want self-paced learning."],
    ["2", "D", "Students want EduChange as an additional platform next to school, not as a replacement.",
     "**Supported (led to our pivot).** 35% would use it as a supplement and 34% would try it first; only 15% would use it as their main way of learning."],
    ["3", "D", "Gamified, interactive tasks increase student engagement.",
     "**Mixed.** 51% of students want games and challenges, but only 16% of teachers rate gamification as useful."],
    ["4", "D", "Teachers want tools that save time, mainly automatic grading and adaptive tasks.",
     "**Supported.** 80% lack time for individual work; 64% want auto-grading and 60% adaptive tasks; 88% would pilot."],
    ["5", "D", "Students will use an AI assistant tied to their teacher’s material instead of, or alongside, general chatbots.",
     "**Untested, critical.** 81% already use ChatGPT or similar tools. They have the habit, but it is unclear whether they would switch."],
    ["6", "F", "Teachers will upload materials and recorded lessons and keep their class library up to date.",
     "**Untested, high risk.** Lack of time is teachers’ top pain, so set-up effort must be minimal."],
    ["7", "V", "Schools or municipalities will pay about €60 per student per year.",
     "**Untested.** Teachers want it, but we have not yet spoken to buyers about price."],
    ["8", "V", "Teachers are unhappy enough with current digital tools to adopt a new one.",
     "**Challenged.** 72% say current tools mostly or fully meet their needs. EduChange must add to them, not replace them."],
    ["9", "V", "Students or parents will pay for extra one-to-one sessions booked through the platform.",
     "**Partly supported.** 26% already use private tutors; 20% miss individual attention from teachers. Willingness to pay is untested."],
    ["10", "F", "LLMs can produce accurate, curriculum-aligned explanations and tests in Lithuanian, under teacher review and GDPR rules.",
     "**Untested.** Technology exists; quality in Lithuanian and data protection for minors still need to be checked in a pilot."],
]
d.table([0.8, 1.2, 6.5, 8.3], [["#", "Type", "Assumption", "Evidence after discovery (Dec 2026)"]] + A)
d.note("Updated in v1.1: assumptions are reordered by risk. v1.0 assumed teachers want an AI-led learning "
       "process and accept an ongoing oversight role. The surveys moved the focus to time-saving tools, "
       "the supplement positioning, and whether teachers will actually populate the platform.")

# ------------------------------------------------------------------ 3. BIC (landscape, one page)
d.page("Landscape")
d.kicker("Deliverable 3")
d.h1("Business Idea Canvas v0.1")
d.para("First working hypothesis, one or two sentences per box. Original version: 27 November 2026. "
       "Wording updated on 11 December 2026 with survey evidence.", d.s_small_i)
H = "3.0cm"
G = "#E6E6E6"
d.table([13.25, 13.25], [
    [{"text": [("CellBold", "1   Target user"), ("SmallItalic", "Who faces the problem, and in which situation?")], "shade": G},
     {"text": [("CellBold", "2   Problem"), ("SmallItalic", "What goes wrong or takes extra effort? What is the consequence?")], "shade": G}],
    [("CellLarge", "High school students (grades 9–12) who fall behind or lose motivation in some subjects and study on their own "
     "after class, and their subject teachers, who have no time to give each student individual help."),
     ("CellLarge", "A single class pace does not fit every student. Gaps stay hidden until tests, and students study alone with "
     "tools that are not linked to their teacher. The result is stress, lower results and teacher overload.")],
    [{"text": [("CellBold", "3   Current alternative"), ("SmallItalic", "How do users handle it today? Where does that approach fall short?")], "shade": G},
     {"text": [("CellBold", "4   Possible technology capability"), ("SmallItalic", "What could technology help users do? What input would it need?")], "shade": G}],
    [("CellLarge", "Classroom lessons and textbooks, plus ChatGPT, YouTube and paid tutors after school. These are not aligned to "
     "the class curriculum, the teacher cannot see them, and tutors are expensive."),
     ("CellLarge", "An AI assistant and adaptive tests built on the teacher’s own materials and recorded lessons, with "
     "gamified progress for students and auto-grading and gap alerts for teachers. Inputs: teacher content, "
     "curriculum, students’ answers.")],
    [{"text": [("CellBold", "5   Most important unresolved assumption"),
               ("SmallItalic", "What must be true for the idea to work, and how will you check it?")], "span": 2, "shade": G}],
    [{"text": [("CellLarge", "Students will regularly use a teacher-linked learning platform **in addition to** regular lessons "
               "(instead of only general chatbots), and teachers will put their materials on it because it saves "
               "them time overall. **Check:** a 4-week classroom pilot with two teachers, measuring weekly active "
               "students and teacher time spent versus saved.")], "span": 2}],
], header=False, shade_header=False, heights=[None, H, None, H, None, "2.1cm"],
   col_shade=None)
d.note("Updated in v1.1: v0.1 described the target user as “teachers and students in grades 8–12” and the problem "
       "as “lack of efficiency, innovation and technological adoption in high school education”. Both are now "
       "more specific, and box 5 now tests the supplement model instead of full self-learning.")

out = sys.argv[1]
d.save(out)
print("saved", out)
