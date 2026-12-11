import sys, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(HERE, "assets", "phoenix_mark.png")

INK = RGBColor(0x1B, 0x1F, 0x2A)
INK2 = RGBColor(0x3A, 0x40, 0x4E)
MUTED = RGBColor(0x6B, 0x70, 0x7C)
PAPER = RGBColor(0xFA, 0xF7, 0xF2)
CARD = RGBColor(0xFF, 0xFF, 0xFF)
LINE = RGBColor(0xE4, 0xDF, 0xD6)
ACC = RGBColor(0xD9, 0x48, 0x1C)       # phoenix orange-red
ACC_SOFT = RGBColor(0xFB, 0xE6, 0xDB)
AMBER = RGBColor(0xF2, 0xA5, 0x41)
GREYBAR = RGBColor(0xC9, 0xC4, 0xBB)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Calibri"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
W, H = 13.333, 7.5
_count = {"n": 0}


# ------------------------------------------------------------------ helpers


def rect(s, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, lw=0.75, radius=None):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(lw)
    sh.shadow.inherit = False
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius
    return sh


def text(s, x, y, w, h, content, size=14, color=INK, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, italic=False, spacing=None, font=FONT, line_spacing=1.08, margin=0):
    """content: str | list of paragraphs; paragraph = str | list of runs; run = str | (str, dict)."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(0)
    paras = content if isinstance(content, list) else [content]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        pfmt = {}
        if isinstance(para, tuple) and isinstance(para[1], dict) and "para" in para[1]:
            para, pfmt = para[0], para[1]
        if pfmt.get("space_before"):
            p.space_before = Pt(pfmt["space_before"])
        runs = para if isinstance(para, list) else [para]
        for r in runs:
            opts = {}
            if isinstance(r, tuple):
                r, opts = r
            run = p.add_run()
            run.text = r
            f = run.font
            f.name = opts.get("font", font)
            f.size = Pt(opts.get("size", size))
            f.bold = opts.get("bold", bold)
            f.italic = opts.get("italic", italic)
            f.color.rgb = opts.get("color", color)
            if spacing:
                rPr = run._r.get_or_add_rPr()
                rPr.set("spc", str(spacing))
    return tb


def P(content, **k):
    k["para"] = True
    return (content, k)


def new_slide(dark=False):
    s = prs.slides.add_slide(BLANK)
    bg = s.background.fill
    bg.solid()
    bg.fore_color.rgb = INK if dark else PAPER
    _count["n"] += 1
    return s


def header(s, kicker, title, sub=None):
    rect(s, 0.6, 0.55, 0.08, 0.42, fill=ACC)
    text(s, 0.82, 0.5, 9, 0.3, kicker.upper(), size=11, color=ACC, bold=True, spacing=200)
    text(s, 0.82, 0.78, 11.9, 0.9, title, size=27, color=INK, bold=True, line_spacing=1.0)
    if sub:
        text(s, 0.82, 1.42, 11.9, 0.4, sub, size=14, color=MUTED)


def footer(s, label="EduChange  ·  Project Phoenix", backup=False):
    text(s, 0.6, 7.05, 6, 0.25, label, size=9.5, color=MUTED)
    tag = f"Backup {backup}" if backup else f"{_count['n']:02d}"
    text(s, 11.7, 7.05, 1.05, 0.25, tag, size=9.5, color=MUTED, align=PP_ALIGN.RIGHT)


def card(s, x, y, w, h, fill=CARD, line=LINE, accent=None):
    c = rect(s, x, y, w, h, fill=fill, line=line, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
    if accent:
        rect(s, x, y + 0.18, 0.06, h - 0.36, fill=accent)
    return c


def pill(s, x, y, w, label, fill=ACC_SOFT, color=ACC, size=10.5, h=0.32):
    rect(s, x, y, w, h, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    text(s, x, y, w, h, label, size=size, color=color, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def num(s, x, y, n, d=0.5, fill=ACC, color=WHITE, size=15):
    c = rect(s, x, y, d, d, fill=fill, shape=MSO_SHAPE.OVAL)
    text(s, x, y, d, d, str(n), size=size, color=color, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def big_stat(s, x, y, w, value, label, vsize=40, color=ACC, lsize=12):
    text(s, x, y, w, 0.7, value, size=vsize, color=color, bold=True)
    text(s, x, y + vsize / 72 * 1.05 + 0.02, w, 0.8, label, size=lsize, color=INK2)


def notes(s, t):
    s.notes_slide.notes_text_frame.text = t


def bar_chart(s, x, y, w, h, cats, vals, highlight, title=None):
    cd = CategoryChartData()
    cd.categories = cats
    cd.add_series("Share of students", vals)
    gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(x), Inches(y), Inches(w), Inches(h), cd)
    ch = gf.chart
    ch.has_legend = False
    ch.has_title = False
    plot = ch.plots[0]
    plot.gap_width = 45
    plot.vary_by_categories = False
    ser = plot.series[0]
    ser.format.fill.solid()
    ser.format.fill.fore_color.rgb = GREYBAR
    for i in range(len(vals)):
        pt = ser.points[i]
        pt.format.fill.solid()
        pt.format.fill.fore_color.rgb = ACC if i in highlight else GREYBAR
    plot.has_data_labels = True
    dl = plot.data_labels
    dl.number_format = '0"%"'
    dl.number_format_is_linked = False
    dl.position = XL_LABEL_POSITION.OUTSIDE_END
    dl.font.size = Pt(12)
    dl.font.bold = True
    dl.font.color.rgb = INK
    dl.font.name = FONT
    ca = ch.category_axis
    ca.reverse_order = True
    ca.tick_labels.font.size = Pt(12)
    ca.tick_labels.font.color.rgb = INK2
    ca.tick_labels.font.name = FONT
    ca.format.line.color.rgb = LINE
    ca.has_major_gridlines = False
    from pptx.enum.chart import XL_TICK_MARK
    ca.major_tick_mark = XL_TICK_MARK.NONE
    va = ch.value_axis
    va.visible = False
    va.has_major_gridlines = False
    va.maximum_scale = max(vals) * 1.18
    va.minimum_scale = 0
    return ch


# ================================================================== 1. TITLE
s = new_slide(dark=True)
rect(s, 0, 0, W, H, fill=INK)
s.shapes.add_picture(LOGO, Inches(7.45), Inches(1.35), width=Inches(5.3))
text(s, 0.9, 1.35, 6.5, 0.35, "EDUCHANGE  ·  TEAM PROJECT PRESENTATION", size=12, color=AMBER, bold=True, spacing=250)
text(s, 0.9, 1.85, 6.5, 1.3, "Project Phoenix", size=60, color=WHITE, bold=True)
text(s, 0.9, 3.05, 6.2, 1.2, "From “replace school” to “extend the classroom”: what 118 survey answers changed in our concept",
     size=20, color=RGBColor(0xD8, 0xD4, 0xCC), line_spacing=1.1)
rect(s, 0.9, 4.55, 1.2, 0.05, fill=ACC)
text(s, 0.9, 4.8, 6.0, 0.9, [
    [("Baha Celik  ·  Viktorija Stucyte  ·  Andrius Ivanov", {"bold": True, "color": WHITE})],
    [("ISM University of Management and Economics  ·  12 December 2026", {"color": RGBColor(0xA9, 0xA6, 0xA0)})],
], size=14, line_spacing=1.3)
notes(s, "Open: We are EduChange. In Week 1 we proposed an AI-powered, gamified platform that could replace parts of "
         "traditional high school teaching. We then surveyed 25 teachers and 93 students. Today: what we learned, and how it "
         "changed Project Phoenix into a platform that extends the classroom instead of replacing it.")

# ================================================================== 2. PROBLEM
s = new_slide()
header(s, "01  ·  Problem and target user", "Students study alone after class, with tools their teacher never sees")
card(s, 0.6, 1.75, 7.55, 2.45, fill=INK, line=None)
text(s, 0.95, 1.95, 6.9, 0.3, "REVISED PROBLEM STATEMENT", size=10.5, color=AMBER, bold=True, spacing=200)
text(s, 0.95, 2.3, 6.95, 1.85,
     "High school students (grades 9–12) struggle to keep up with a single classroom pace in some subjects. "
     "When they study alone, they use tools that are not linked to what their teacher taught. Teachers, short on time, "
     "find the gaps only when tests reveal them.", size=16, color=WHITE, line_spacing=1.12)

# who / when / why
cols = [("WHO", "Students in grades 9–12 who fall behind in some subjects; their subject teachers"),
        ("WHEN", "In the evening, doing homework or preparing for a test, alone"),
        ("WHY IT MATTERS", "Hidden gaps add up and lead to stress, weaker exam results and paid tutoring")]
for i, (k, v) in enumerate(cols):
    x = 0.6 + i * 2.55
    text(s, x, 4.45, 2.4, 0.3, k, size=10.5, color=ACC, bold=True, spacing=150)
    text(s, x, 4.75, 2.35, 1.1, v, size=13, color=INK)

# workarounds
card(s, 8.45, 1.75, 4.3, 4.2)
text(s, 8.75, 1.95, 3.8, 0.3, "WHAT STUDENTS DO TODAY", size=10.5, color=ACC, bold=True, spacing=150)
wa = [("81%", "ask ChatGPT or other AI"), ("47%", "watch YouTube lessons"), ("45%", "ask teachers, friends, parents"),
      ("26%", "pay private tutors (€15–40/h)"), ("14%", "use online learning platforms")]
for i, (v, l) in enumerate(wa):
    y = 2.4 + i * 0.62
    text(s, 8.75, y, 1.05, 0.5, v, size=22, color=ACC if i == 0 else INK, bold=True)
    text(s, 9.8, y + 0.08, 2.85, 0.5, l, size=13, color=INK2)
text(s, 8.75, 5.5, 3.8, 0.4, "None of these is linked to the teacher’s course.", size=12, color=MUTED, italic=True)

# stakeholder strip
rect(s, 0.6, 6.15, 12.15, 0.7, fill=ACC_SOFT, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.2)
text(s, 0.85, 6.15, 11.7, 0.7, [[("Users ", {"bold": True, "color": ACC}), ("students and teachers     ", {}),
                                 ("Gatekeeper ", {"bold": True, "color": ACC}), ("the teacher, who must put content in     ", {}),
                                 ("Buyer ", {"bold": True, "color": ACC}), ("school leaders and municipalities; parents for individual plans", {})]],
     size=13, color=INK, anchor=MSO_ANCHOR.MIDDLE)
footer(s)
notes(s, "Problem: one class pace does not fit everyone. Only 18% of students say the pace usually fits. After class, students "
         "learn alone with ChatGPT (81%), YouTube or tutors, and none of it is connected to their teacher. Teachers (80% lack time) "
         "find gaps only at tests. The user is not the buyer: schools or municipalities pay, and the teacher is the gatekeeper.")

# ================================================================== 3. DISCOVERY
s = new_slide()
header(s, "02  ·  Customer discovery and evidence", "Students asked for an addition to school, not a replacement")
# method strip
pill(s, 0.82, 1.62, 2.35, "25 teachers surveyed")
pill(s, 3.27, 1.62, 2.35, "93 students, grades 8–12")
pill(s, 5.72, 1.62, 2.4, "Online, 7–8 Dec 2026", fill=RGBColor(0xEE, 0xEA, 0xE3), color=INK2)

card(s, 0.6, 2.15, 6.2, 4.7)
text(s, 0.9, 2.3, 5.7, 0.6, [[("“How would you use such a platform if it were free?”", {"bold": True})],
                             [("Students, n = 93", {"color": MUTED, "size": 11})]], size=13.5, color=INK)
bar_chart(s, 0.75, 2.95, 5.95, 3.15,
          ["Next to regular lessons", "Not sure, try it first", "Main way, with teacher", "Instead of some lessons", "Would not use it"],
          [100*33/93, 100*32/93, 100*14/93, 100*10/93, 100*4/93], highlight={0})
text(s, 0.9, 6.15, 5.7, 0.6, [[("Surprise: ", {"bold": True, "color": ACC}),
                               ("we assumed students wanted school replaced. Only 15% do. This finding changed our concept.", {})]],
     size=12, color=INK)

findings = [
    ("81%", "of students already use ChatGPT when stuck", "The AI habit exists, but outside the teacher’s view. We decided to ground the AI in the teacher’s material."),
    ("64%", "of teachers want auto-grading; 60% adaptive tasks", "Teachers adopt what saves time. 80% lack time for individual work."),
    ("72%", "of teachers are satisfied with current tools", "This contradicts our Week 1 assumption, so we position EduChange as an add-on that integrates."),
]
for i, (v, h, b) in enumerate(findings):
    y = 2.15 + i * 1.32
    card(s, 7.05, y, 5.7, 1.18, accent=ACC if i == 0 else (AMBER if i == 1 else INK2))
    text(s, 7.3, y + 0.14, 1.3, 0.6, v, size=28, color=INK, bold=True)
    text(s, 8.55, y + 0.14, 4.05, 0.5, h, size=13, color=INK, bold=True)
    text(s, 8.55, y + 0.55, 4.05, 0.6, b, size=11.5, color=INK2)
text(s, 7.05, 6.2, 5.7, 0.7, [[("Still to test: ", {"bold": True, "color": ACC}),
                               ("willingness to pay (not asked), buyers’ view (no school leaders surveyed), and real use versus stated intent. "
                                "Convenience samples, self-reported answers.", {})]], size=11.5, color=INK2)
footer(s)
notes(s, "Method: two online surveys in Lithuanian on 7–8 December. 25 teachers and 93 students, recruited through our networks, "
         "so a convenience sample. Observed: only 15% want it as their main way of learning; 35% as an addition; 34% want to try first. "
         "This surprised us and changed the concept. Also: 81% already use ChatGPT; teachers want auto-grading (64%) and adaptive tasks (60%). "
         "A contradicting finding: 72% of teachers are satisfied with their current tools, so we must be an add-on. "
         "Limits: self-reported, no buyers yet, no pricing questions.")

# ================================================================== 4. PERSONAS
s = new_slide()
header(s, "03  ·  Personas and Jobs-to-be-Done", "Our primary user is Emma, the overwhelmed student")
# primary persona large card
card(s, 0.6, 1.75, 6.6, 5.1, fill=INK, line=None)
pill(s, 0.95, 1.98, 1.85, "PRIMARY PERSONA", fill=ACC, color=WHITE, size=10)
text(s, 0.95, 2.45, 6, 0.6, [[("Emma, 16", {"bold": True, "size": 26, "color": WHITE}),
                              ("   grade 10, overwhelmed student", {"size": 15, "color": RGBColor(0xC9, 0xC5, 0xBD)})]])
text(s, 0.95, 3.1, 5.95, 0.8, "“I don’t want more school. I just want to understand what we did in class, at my own speed, before the test.”",
     size=14, color=AMBER, italic=True)
text(s, 0.95, 3.95, 5.9, 0.3, "JOB TO BE DONE", size=10.5, color=AMBER, bold=True, spacing=150)
text(s, 0.95, 4.25, 5.95, 1.3, [[("When ", {"bold": True}), ("I don’t understand today’s lesson, ", {}),
                                 ("I want to ", {"bold": True}), ("go over it again with explanations based on my teacher’s material, ", {}),
                                 ("so I can ", {"bold": True}), ("do my homework without guessing.", {})]],
     size=15.5, color=WHITE, line_spacing=1.12)
text(s, 0.95, 5.65, 2.9, 0.3, "TOP PAIN", size=10.5, color=AMBER, bold=True, spacing=150)
text(s, 0.95, 5.93, 2.9, 0.8, "Workload and stress (65%); hard topics (62%)", size=13, color=WHITE)
text(s, 4.0, 5.65, 2.9, 0.3, "DESIRED GAIN", size=10.5, color=AMBER, bold=True, spacing=150)
text(s, 4.0, 5.93, 2.9, 0.8, "Learn at her own pace (52%) with explanations (44%)", size=13, color=WHITE)

secondary = [
    ("Lucas, 17", "Disengaged digital learner", "When I practise on my own, I want interactive, levelled tasks with stats, so I stay motivated.",
     "51% want games and challenges · 44% find lessons boring"),
    ("Laura, 44", "Time-constrained maths teacher", "When students hand in tests, I want them graded automatically, so I can spend the time helping.",
     "80% lack time · 64% want auto-grading"),
]
for i, (n, r, j, e) in enumerate(secondary):
    y = 1.75 + i * 2.6
    card(s, 7.45, y, 5.3, 2.45)
    text(s, 7.75, y + 0.2, 4.8, 0.45, [[(n, {"bold": True, "size": 19}), ("   " + r, {"size": 13, "color": MUTED})]], color=INK)
    text(s, 7.75, y + 0.75, 4.75, 1.1, j, size=13.5, color=INK, italic=True)
    text(s, 7.75, y + 1.85, 4.75, 0.4, e, size=11.5, color=ACC, bold=True)
footer(s)
notes(s, "Three evidence-based composite personas. Emma is primary: workload/stress (65%) and hard-to-understand topics (62%) are "
         "the most common student answers. Her job: understand today’s lesson again, using her teacher’s material, at her own pace. "
         "Lucas drives daily engagement through gamification and stats. Note that the demand for statistics is inferred, not measured. "
         "Laura is the gatekeeper: without her material, there is nothing for Emma to learn from, so the platform must save her time.")

# ================================================================== 5. CONCEPT / IDEA SKETCH PAD
s = new_slide()
header(s, "04  ·  Selected concept and Idea Sketch Pad", "One class, two sides: the teacher’s course becomes a self-paced space")
steps = [
    ("1", "Laura uploads", "Slides, PDFs and recorded lessons she already has. AI drafts questions; she approves them."),
    ("2", "Emma studies", "Replays the lesson and asks the AI assistant, which answers only from class material."),
    ("3", "Emma practises", "Adaptive, gamified homework and tests in short steps, graded automatically."),
    ("4", "Gap alert", "Laura’s dashboard flags who struggles with which topic, before the test."),
    ("5", "1-on-1 time", "Emma privately requests extra time; it goes into Laura’s consultation hours."),
]
bw = 2.3
for i, (n, t, d) in enumerate(steps):
    x = 0.6 + i * (bw + 0.16)
    card(s, x, 1.75, bw, 2.45)
    num(s, x + 0.2, 1.93, n, d=0.48)
    text(s, x + 0.78, 1.98, bw - 0.9, 0.42, t, size=14.5, color=INK, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.2, 2.55, bw - 0.38, 1.6, d, size=12, color=INK2)
    if i < 4:
        a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + bw - 0.02), Inches(2.85), Inches(0.2), Inches(0.24))
        a.fill.solid(); a.fill.fore_color.rgb = ACC; a.line.fill.background()

# technology / inputs / vs workaround
blocks = [
    ("Enabling technology", "LLM with retrieval over the teacher’s content (RAG); adaptive item selection; auto-grading; gamification engine; EU hosting for GDPR."),
    ("Inputs it needs", "Teacher materials and recorded lessons, the national curriculum, students’ answers and activity, and teacher approval of AI questions."),
    ("Vs today’s workaround", "ChatGPT is generic and invisible to the teacher; tutors cost €15–40/h. Here, help is aligned to the course and the teacher sees it."),
]
for i, (t, d) in enumerate(blocks):
    x = 0.6 + i * 2.95
    text(s, x, 4.45, 2.8, 0.3, t.upper(), size=10.5, color=ACC, bold=True, spacing=120)
    text(s, x, 4.78, 2.8, 1.5, d, size=12, color=INK)

card(s, 9.5, 4.4, 3.25, 2.45, fill=INK, line=None)
text(s, 9.75, 4.55, 2.85, 0.3, "WHY THIS CONCEPT", size=10.5, color=AMBER, bold=True, spacing=120)
text(s, 9.75, 4.9, 2.85, 1.95, [
    [("✕  Replace lessons", {"bold": True, "color": RGBColor(0xC9, 0xC5, 0xBD)})],
    [("Only 15% of students want it", {"size": 11, "color": RGBColor(0xA9, 0xA6, 0xA0)})],
    P([("✕  Teacher-only grading tool", {"bold": True, "color": RGBColor(0xC9, 0xC5, 0xBD)})], space_before=5),
    [("Misses the student pain and engagement", {"size": 11, "color": RGBColor(0xA9, 0xA6, 0xA0)})],
    P([("✓  Supplement to own classes", {"bold": True, "color": WHITE})], space_before=5),
    [("Fits both surveys", {"size": 11, "color": AMBER})],
], size=12.5, color=WHITE)
footer(s)
notes(s, "Storyboard of the selected concept. Laura uploads what she already has, and AI suggests questions she approves. Emma replays "
         "the lesson and asks an assistant grounded in that material. She practises adaptive, gamified tasks that are auto-graded. "
         "Laura gets gap alerts and Emma can privately request 1-on-1 time. Technology: an LLM with retrieval over the teacher’s content, "
         "adaptive item selection and auto-grading, hosted in the EU. We considered (a) replacing lessons, which our Week 1 idea and "
         "only 15% of students want, and (b) a teacher-only grading tool, which misses student engagement. We chose the supplement.")

# ================================================================== 6. VPC
s = new_slide()
header(s, "05  ·  Value Proposition Canvas", "Every core feature answers a job, pain or gain of Emma’s")
rows = [
    ("Understand topics missed in class", "job", "Lesson replays and an AI assistant grounded in class material"),
    ("Heavy workload and stress (65%)", "pain", "Short adaptive steps; the work is broken into achievable pieces"),
    ("Hard-to-understand topics (62%)", "pain", "Early gap detection sends help before the test"),
    ("Not look slow in front of the class", "job", "Private “request 1-on-1 time” button"),
    ("Learn at own pace (52%), with games (51%)", "gain", "Self-paced library, XP, streaks, class challenges"),
    ("Exam preparation (41%)", "gain", "Matura-style practice mode with progress statistics"),
]
text(s, 0.6, 1.72, 5.6, 0.3, "CUSTOMER PROFILE: EMMA", size=10.5, color=ACC, bold=True, spacing=150)
text(s, 7.15, 1.72, 5.6, 0.3, "VALUE MAP: EDUCHANGE", size=10.5, color=ACC, bold=True, spacing=150)
for i, (c, kind, f) in enumerate(rows):
    y = 2.05 + i * 0.56
    card(s, 0.6, y, 5.75, 0.47)
    pill(s, 0.72, y + 0.1, 0.62, kind.upper(), size=8.5, h=0.27,
         fill=ACC_SOFT if kind == "pain" else RGBColor(0xEE, 0xEA, 0xE3), color=ACC if kind == "pain" else INK2)
    text(s, 1.45, y, 4.8, 0.47, c, size=12.5, color=INK, anchor=MSO_ANCHOR.MIDDLE)
    a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(6.48), Inches(y + 0.13), Inches(0.55), Inches(0.21))
    a.fill.solid(); a.fill.fore_color.rgb = GREYBAR; a.line.fill.background()
    card(s, 7.15, y, 5.6, 0.47)
    text(s, 7.35, y, 5.3, 0.47, f, size=12.5, color=INK, anchor=MSO_ANCHOR.MIDDLE)

# the one link
card(s, 0.6, 5.55, 12.15, 1.3, fill=INK, line=None)
text(s, 0.9, 5.68, 3.2, 0.3, "ONE CLEAR LINK", size=10.5, color=AMBER, bold=True, spacing=150)
link = [("Finding", "81% of students ask ChatGPT when stuck, but its answers may not match what the teacher will test."),
        ("Design choice", "The AI assistant answers only from the teacher’s uploaded material and cites the lesson."),
        ("Result", "It builds on an existing habit, the answers are trustworthy, and the teacher sees the questions.")]
for i, (k, v) in enumerate(link):
    x = 0.9 + i * 3.95
    text(s, x, 6.0, 3.7, 0.85, [[(k + ": ", {"bold": True, "color": AMBER}), (v, {})]], size=12.5, color=WHITE)
footer(s)
notes(s, "Each row links one of Emma’s jobs, pains or gains to a specific feature. The clearest link: 81% use ChatGPT, but it is "
         "generic and invisible to the teacher. So our AI assistant answers only from the teacher’s material. It builds on an "
         "existing habit while fixing its weakness. Full canvases for students and for schools and teachers are in the backup slides.")

# ================================================================== 7. LEAN CANVAS
s = new_slide()
header(s, "06  ·  Lean Canvas and viability", "Teachers adopt it for free, schools pay per student, students can upgrade")
cards = [
    ("Who adopts", "Teachers who said “definitely yes” to a pilot (64%), then their students (grades 9–12)."),
    ("Who pays", "Schools: €60 per student per year after a free pilot semester. Private gymnasiums first, municipal schools later."),
    ("How we reach them", "Teacher networks, direct sales to school leaders, municipal education departments, and student word of mouth."),
]
for i, (t, d) in enumerate(cards):
    x = 0.6 + i * 4.1
    card(s, x, 1.75, 3.95, 1.85, accent=ACC)
    text(s, x + 0.3, 1.92, 3.5, 0.35, t, size=15, color=INK, bold=True)
    text(s, x + 0.3, 2.35, 3.5, 1.2, d, size=12.5, color=INK2)

# revenue mini table
card(s, 0.6, 3.8, 6.05, 3.05)
text(s, 0.9, 3.95, 5.5, 0.3, "REVENUE STREAMS", size=10.5, color=ACC, bold=True, spacing=150)
rev = [("School licence (B2B)", "€60 / student / year"),
       ("Student Plus (B2C)", "€9.99 / month, was €300"),
       ("1-on-1 sessions (B2C)", "€20–30/h, 15% fee"),
       ("1-on-1 in licensed schools", "included")]
for i, (k, v) in enumerate(rev):
    y = 4.35 + i * 0.5
    text(s, 0.9, y, 3.2, 0.4, k, size=13, color=INK)
    text(s, 4.0, y, 2.5, 0.4, v, size=13, color=INK, bold=True, align=PP_ALIGN.RIGHT)
    if i < 3:
        rect(s, 0.9, y + 0.44, 5.6, 0.012, fill=LINE)
text(s, 0.9, 6.38, 5.6, 0.4, "Costs: ~€300k in year 1 (50% technology). Variable LLM cost per active student.",
     size=11, color=MUTED, italic=True)

kpis = [("Key assumption", "Schools will pay €60/student/year for a supplementary tool. Not yet asked."),
        ("Success metric", "≥ 60% of students active weekly in a class; teachers save ≥ 1 hour a week."),
        ("Critical partner", "Pilot gymnasiums and their teachers, who supply the content.")]
for i, (t, d) in enumerate(kpis):
    y = 3.8 + i * 1.04
    card(s, 6.85, y, 5.9, 0.92, fill=INK if i == 0 else CARD, line=None if i == 0 else LINE)
    text(s, 7.1, y + 0.13, 1.9, 0.7, t, size=13, color=AMBER if i == 0 else ACC, bold=True)
    text(s, 9.0, y + 0.13, 3.6, 0.7, d, size=12, color=WHITE if i == 0 else INK)
footer(s)
notes(s, "Viability. Adoption is bottom-up: teachers who want to pilot (64% said definitely yes) bring their classes. The buyer is the "
         "school or municipality, at €60 per student per year after a free pilot semester. We cut the individual price from €300 to a "
         "proposed €9.99 a month so it is below one tutoring hour. The key assumption, which we have not tested, is that schools pay for a "
         "supplementary tool. Success metric: 60% weekly active students per class, and teachers saving at least an hour a week.")

# ================================================================== 8. CHANGE + NEXT TEST
s = new_slide()
header(s, "07  ·  What changed and what we test next", "Next: test real use, not stated intent")
# before / after
card(s, 0.6, 1.75, 5.7, 1.75)
text(s, 0.9, 1.9, 2.5, 0.3, "BEFORE  ·  WEEK 1", size=10.5, color=MUTED, bold=True, spacing=150)
text(s, 0.9, 2.25, 5.2, 1.6, "“An AI-powered platform that can replace traditional high school education.” Teachers oversee an AI-led process. "
     "€300/month individual plan.", size=13.5, color=INK2, italic=True)
a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(6.38), Inches(2.45), Inches(0.5), Inches(0.38))
a.fill.solid(); a.fill.fore_color.rgb = ACC; a.line.fill.background()
card(s, 6.95, 1.75, 5.8, 1.75, fill=ACC_SOFT, line=None)
text(s, 7.25, 1.9, 3.5, 0.3, "AFTER  ·  WEEK 2", size=10.5, color=ACC, bold=True, spacing=150)
text(s, 7.25, 2.25, 5.3, 1.6, "An additional platform attached to each student’s own classes. The teacher owns the content, "
     "and AI saves the teacher’s time. €9.99/month individual plan.", size=13.5, color=INK, bold=True)
text(s, 0.6, 3.68, 12, 0.35, [[("Evidence: ", {"bold": True, "color": ACC}),
                               ("only 15% of students want it as their main way of learning; 35% as an addition.", {})]], size=12.5, color=INK2)

# test card
card(s, 0.6, 4.2, 12.15, 2.65, fill=INK, line=None)
text(s, 0.9, 4.4, 6, 0.3, "RISKIEST ASSUMPTION", size=10.5, color=AMBER, bold=True, spacing=150)
text(s, 0.9, 4.72, 3.6, 1.7, "Students will use a teacher-linked platform every week, alongside ChatGPT, and teachers will fill it with content.",
     size=14, color=WHITE, bold=True)
cells = [("Test", "4-week pilot of our demo with 2 maths teachers and about 50 students in grades 10–11"),
         ("We observe", "Weekly active students, homework done on the platform, AI questions asked, and teacher time spent vs saved")]
for i, (k, v) in enumerate(cells):
    x = 4.75 + i * 2.65
    text(s, x, 4.4, 2.45, 0.3, k.upper(), size=10.5, color=AMBER, bold=True, spacing=150)
    text(s, x, 4.72, 2.5, 1.9, v, size=12.5, color=WHITE)
text(s, 10.05, 4.4, 2.5, 0.3, "DECISION", size=10.5, color=AMBER, bold=True, spacing=150)
dec = [("Proceed", "≥ 60% weekly active, time saved", ACC),
       ("Revise", "30–60% active", AMBER),
       ("Pause", "< 30% active", GREYBAR)]
for i, (k, v, c) in enumerate(dec):
    y = 4.72 + i * 0.68
    rect(s, 10.05, y + 0.06, 0.14, 0.38, fill=c)
    text(s, 10.3, y, 2.4, 0.6, [[(k, {"bold": True, "color": WHITE})], [(v, {"size": 10.5, "color": RGBColor(0xC9, 0xC5, 0xBD)})]], size=12.5)
footer(s)
notes(s, "Before and after. In Week 1 the platform replaced school; now it is attached to each student’s own classes. That change is "
         "traced to one finding: only 15% want it as their main way of learning. The riskiest remaining assumption is real usage: "
         "students saying yes is not the same as using it. Test: a 4-week pilot with two maths teachers and about 50 students. "
         "We proceed if at least 60% are active every week and teachers save time; we revise between 30% and 60%; we pause below 30%. "
         "In parallel, we will put the €60 price in front of five school leaders.")

# ================================================================== 9. CLOSE
s = new_slide(dark=True)
s.shapes.add_picture(LOGO, Inches(9.85), Inches(0.75), width=Inches(2.5))
text(s, 0.9, 1.3, 8, 0.35, "WHAT WE LEARNED", size=12, color=AMBER, bold=True, spacing=250)
text(s, 0.9, 1.8, 8.2, 1.6, "Students don’t want a new school. They want their own teacher’s class, available at their own pace.",
     size=32, color=WHITE, bold=True, line_spacing=1.05)
take = [("Evidence", "118 survey answers; 81% already use AI to study"),
        ("Change", "From a replacement to a supplement attached to each class"),
        ("Next", "4-week classroom pilot with clear proceed, revise and pause criteria")]
for i, (k, v) in enumerate(take):
    x = 0.9 + i * 3.95
    rect(s, x, 4.15, 0.6, 0.05, fill=ACC)
    text(s, x, 4.35, 3.6, 0.3, k.upper(), size=11, color=AMBER, bold=True, spacing=150)
    text(s, x, 4.7, 3.6, 0.9, v, size=15, color=WHITE)
text(s, 0.9, 6.3, 8, 0.5, "Thank you. Questions?", size=22, color=WHITE, bold=True)
text(s, 8.4, 6.42, 4.3, 0.4, "Backup: Idea Sketch Pad · Lean Canvas · VPCs · BMC · data", size=11,
     color=RGBColor(0xA9, 0xA6, 0xA0), align=PP_ALIGN.RIGHT)
notes(s, "Close with the takeaway, then open for questions. Backup slides hold the full Idea Sketch Pad, Lean Canvas, both Value "
         "Proposition Canvases, the BMC and the survey data, if questions go into detail.")


# ================================================================== BACKUP
def grid_slide(title, kicker, boxes, label, note_text=None, size=10.5):
    """boxes: list of (x, y, w, h, heading, lines, highlight)"""
    s = new_slide()
    header(s, kicker, title)
    for (x, y, w, h, hd, lines, hl) in boxes:
        card(s, x, y, w, h, fill=ACC_SOFT if hl else CARD, line=None if hl else LINE)
        text(s, x + 0.15, y + 0.1, w - 0.3, 0.3, hd.upper(), size=9.5, color=ACC, bold=True, spacing=100)
        text(s, x + 0.15, y + 0.4, w - 0.3, h - 0.5, [P(l, space_before=2) for l in lines], size=size, color=INK, line_spacing=1.02)
    footer(s, backup=label)
    if note_text:
        notes(s, note_text)
    return s


# B1 Idea sketch pad (full)
s = new_slide()
header(s, "Backup  ·  Idea Sketch Pad", "Concept: an AI class space that extends each teacher’s course")
fields = [
    ("Concept name", "Project Phoenix: the class space. Your teacher’s course, available at your own pace."),
    ("For whom", "Students in grades 9–12 who struggle with pace and study alone (Emma, Lucas); their subject teachers (Laura)."),
    ("Situation", "After class, at homework or test time. Today: ChatGPT, YouTube, tutors, none linked to the teacher."),
    ("How it works", "Teacher uploads materials and recorded lessons → AI drafts questions, teacher approves → students study, ask the grounded AI assistant, practise adaptive gamified tasks → auto-grading → gap alerts → 1-on-1 request."),
    ("Enabling technology", "LLM with retrieval (RAG) over teacher content; adaptive item selection; auto-grading; gamification engine; EU-hosted, GDPR-compliant data."),
    ("Inputs needed", "Teacher content, curriculum, student answers and activity data, and teacher approval of AI-generated questions."),
    ("Concepts considered", "A: AI platform that replaces lessons (Week 1). B: grading tool for teachers only. C: supplement attached to own classes. We chose C."),
    ("Why C", "Matches students (35% want an addition, only 15% a replacement) and teachers (time-saving features: 64% auto-grading, 60% adaptive tasks)."),
]
for i, (k, v) in enumerate(fields):
    col, row = i % 2, i // 2
    x = 0.6 + col * 6.12
    y = 1.75 + row * 1.27
    card(s, x, y, 6.0, 1.15, fill=ACC_SOFT if k == "Why C" else CARD, line=None if k == "Why C" else LINE)
    text(s, x + 0.2, y + 0.12, 1.85, 0.9, k, size=12.5, color=ACC, bold=True)
    text(s, x + 2.05, y + 0.12, 3.8, 0.95, v, size=11.5, color=INK)
footer(s, backup="B1")

# B2 Lean canvas full
c = 12.15 / 5
x0, y0 = 0.6, 1.6
grid_slide("Lean Canvas v0.2 (full)", "Backup  ·  Lean Canvas", [
    (x0, y0, c - 0.08, 2.75, "Problem", ["1. One class pace does not fit (only 18% say it usually fits; 62% find topics hard)",
                                         "2. Self-study in tools not linked to the teacher (81% ChatGPT)",
                                         "3. Teachers lack time for individual work (80%)"], False),
    (x0 + c, y0, c - 0.08, 1.75, "Solution", ["Class library and recorded lessons", "AI assistant grounded in class content",
                                               "Adaptive gamified tasks, auto-graded", "Gap alerts and 1-on-1 requests"], False),
    (x0 + 2 * c, y0, c - 0.08, 2.75, "Unique value proposition", ["Learn your own teacher’s course at your own pace, with an AI tutor that knows your curriculum and a teacher who sees when you need help.",
                                                                  "An addition to school, not a replacement."], True),
    (x0 + 3 * c, y0, c - 0.08, 1.75, "Unfair advantage", ["Teacher-curated content for each class and a learning-data loop",
                                                          "Lithuanian curriculum alignment; pilot relationships"], False),
    (x0 + 4 * c, y0, c - 0.08, 2.75, "Customer segments", ["Users: students grades 9–12; subject teachers",
                                                            "Buyers: private gymnasiums first, then municipal schools",
                                                            "Individual: students and parents (B2C)"], False),
    (x0 + c, y0 + 1.85, c - 0.08, 2.15, "Key metrics", ["Weekly active students ≥ 60%", "Homework completed on platform",
                                                        "Teacher time saved", "AI answers rated helpful", "Pilot-to-paid conversion"], False),
    (x0 + 3 * c, y0 + 1.85, c - 0.08, 2.15, "Channels", ["Free pilot semester via teacher networks", "Direct sales to school leaders",
                                                          "Municipalities; EdTech events", "Student word of mouth"], False),
    (x0, y0 + 2.85, c - 0.08, 1.15, "Existing alternatives", ["ChatGPT 81%, YouTube 47%, tutors 26%, e-diaries"], False),
    (x0 + 2 * c, y0 + 2.85, c - 0.08, 1.15, "High-level concept", ["“Your class’s own Khan Academy, with Duolingo-style practice and your teacher in the loop.”"], False),
    (x0 + 4 * c, y0 + 2.85, c - 0.08, 1.15, "Early adopters", ["Maths and science teachers who said “definitely yes”; matura candidates"], False),
    (x0, y0 + 4.1, 6.0, 1.25, "Cost structure", ["~€300k in year 1: technology and design 50%, content 20%, operations and legal 15%, marketing 7%, risk 8%. Variable: LLM cost per active student."], False),
    (x0 + 6.08, y0 + 4.1, 6.07, 1.25, "Revenue streams", ["School licence €60/student/year after free pilot · Student Plus €9.99/month · 1-on-1 sessions €20–30/h, 15% fee"], False),
], "B2")


def vpc_slide(title, label, products, relievers, creators, jobs, pains, gains):
    s = new_slide()
    header(s, f"Backup  ·  Value Proposition Canvas", title)
    cw = 12.15 / 6
    cols = [("Products and services", products), ("Pain relievers", relievers), ("Gain creators", creators),
            ("Customer jobs", jobs), ("Pains", pains), ("Gains", gains)]
    text(s, 0.6, 1.62, 6, 0.3, "VALUE MAP", size=10.5, color=ACC, bold=True, spacing=150)
    text(s, 0.6 + 3 * cw, 1.62, 6, 0.3, "CUSTOMER PROFILE", size=10.5, color=ACC, bold=True, spacing=150)
    for i, (hd, items) in enumerate(cols):
        x = 0.6 + i * cw + (0.12 if i >= 3 else 0)
        w = cw - 0.1 - (0.04 if i >= 3 else 0)
        card(s, x, 1.95, w, 4.9, fill=ACC_SOFT if i >= 3 else CARD, line=None if i >= 3 else LINE)
        text(s, x + 0.13, 2.05, w - 0.26, 0.35, hd, size=12.5, color=INK, bold=True)
        text(s, x + 0.13, 2.45, w - 0.26, 4.3, [P("• " + it, space_before=3) for it in items], size=10.5, color=INK2)
    footer(s, backup=label)


vpc_slide("Students (Emma and Lucas)", "B3",
          ["Class library and recorded lessons", "AI assistant grounded in class content", "Adaptive homework and tests",
           "XP, levels, streaks, class challenges", "Progress and statistics dashboard", "Matura practice mode", "Request 1-on-1 time"],
          ["Replay or ask instead of waiting for the next lesson", "Short adaptive steps reduce overload", "Answers match what will be tested",
           "Early gap detection", "Private help request"],
          ["Own pace and time", "Practice feels like progress", "Visible improvement", "Exam confidence", "Tasks at my level"],
          ["Understand missed topics", "Finish homework, prepare for tests", "Prepare for matura", "Manage own study time",
           "Feel confident (emotional)", "Not look slow (social)"],
          ["Workload and stress 65%", "Hard topics 62%", "Low motivation 53%", "Boring lessons 44%", "Pace too fast or uneven",
           "ChatGPT not aligned to the teacher", "Tutors €15–40/h"],
          ["Own pace 52%", "Games and challenges 51%", "AI explanations 44%", "Exam prep 41%", "Level-matched tasks 39%", "Anytime, anywhere 26%"])

vpc_slide("Schools and Teachers (Laura)", "B4",
          ["Teacher dashboard and analytics", "AI-suggested test builder", "Auto-grading and feedback", "Adaptive assignments",
           "Gap alerts", "Content upload", "1-on-1 scheduling", "EU-hosted, GDPR-compliant"],
          ["Grading time returned", "Differentiation handled", "See who struggles, on what", "Works with existing e-diary",
           "Upload what you already have", "Teacher approves all AI items"],
          ["Evidence for parent meetings", "Time for students in need", "Measurable progress for leaders", "Modern school image"],
          ["Cover the curriculum in a mixed class", "Assess and give feedback", "Spot struggling students early", "Differentiate tasks",
           "Report progress", "Leader: results within budget"],
          ["No time for individual work 80%", "Mixed abilities 80%", "Low motivation 48%", "Admin workload 24%",
           "Hard to track progress 24%", "New tools take time; GDPR"],
          ["Auto-grading 64%", "Adaptive tasks 60%", "Curriculum in one place 56%", "Progress tracking 32%", "Gap identification 32%"])

# B5 BMC
c = 12.15 / 5
grid_slide("Business Model Canvas v0.2", "Backup  ·  Business Model Canvas", [
    (x0, y0, c - 0.08, 4.0, "Key partners", ["Pilot gymnasiums and teachers", "Municipal education departments", "National Agency for Education",
                                              "E-diary and platform providers", "LLM and EU cloud providers", "ISM and teacher networks", "Verified tutors"], False),
    (x0 + c, y0, c - 0.08, 1.95, "Key activities", ["Platform and AI development", "Curriculum alignment and quality checks",
                                                     "Teacher onboarding", "Pilots and sales; data protection"], False),
    (x0 + c, y0 + 2.05, c - 0.08, 1.95, "Key resources", ["AI and software engineers, UX", "EU-hosted LLM infrastructure",
                                                           "Teacher-curated content", "Learning data; trust of schools"], False),
    (x0 + 2 * c, y0, c - 0.08, 4.0, "Value propositions", ["Students: own teacher’s course at own pace, grounded AI tutor, gamified practice, 1-on-1 time",
                                                            "Teachers: auto-grading, adaptive tasks, gap alerts",
                                                            "Schools: measurable progress, GDPR-safe add-on"], True),
    (x0 + 3 * c, y0, c - 0.08, 1.95, "Customer relationships", ["Free pilot with onboarding", "Teacher ambassadors",
                                                                 "School success manager", "Self-service for students"], False),
    (x0 + 3 * c, y0 + 2.05, c - 0.08, 1.95, "Channels", ["Teacher networks, direct sales", "Municipalities",
                                                          "Web and mobile app", "Word of mouth; parents via school"], False),
    (x0 + 4 * c, y0, c - 0.08, 4.0, "Customer segments", ["Users: students grades 9–12; subject teachers",
                                                           "Buyers: private gymnasiums, municipal schools", "Individual: students and parents",
                                                           "Multi-sided: teachers supply the content"], False),
    (x0, y0 + 4.1, 6.0, 1.25, "Cost structure", ["~€300k in year 1: technology 50%, content 20%, operations and legal 15%, marketing 7%, risk 8%; LLM cost per active student"], False),
    (x0 + 6.08, y0 + 4.1, 6.07, 1.25, "Revenue streams", ["€60/student/year school licence · €9.99/month Student Plus · 1-on-1 sessions (15% fee); included in licensed schools"], False),
], "B5")

# B6 data
s = new_slide()
header(s, "Backup  ·  Survey data", "Teachers want time back; students want pace, play and explanations")
card(s, 0.6, 1.75, 6.0, 5.1)
text(s, 0.85, 1.9, 5.5, 0.5, [[("Teachers: most useful features", {"bold": True})], [("n = 25, multi-select", {"size": 11, "color": MUTED})]], size=13.5, color=INK)
bar_chart(s, 0.7, 2.55, 5.8, 4.2, ["Automatic grading", "Adaptive tasks", "Curriculum in one place", "Progress tracking",
                                   "Gap identification", "Gamification"], [64, 60, 56, 32, 32, 16], highlight={0, 1})
card(s, 6.75, 1.75, 6.0, 5.1)
text(s, 7.0, 1.9, 5.5, 0.5, [[("Students: most attractive features", {"bold": True})], [("n = 93, multi-select", {"size": 11, "color": MUTED})]], size=13.5, color=INK)
bar_chart(s, 6.85, 2.55, 5.8, 4.2, ["Own pace", "Games, challenges", "AI explanations", "Exam preparation", "Level-matched tasks",
                                    "Anytime, anywhere"], [51.6, 50.5, 44.1, 40.9, 38.7, 25.8], highlight={0, 1})
footer(s, backup="B6")

# B7 week 1 BIC
grid_slide("Where we started: Business Idea Canvas v0.1 (Week 1)", "Backup  ·  Week 1", [
    (0.6, 1.75, 6.0, 1.6, "1  Target user", ["Teachers and students, grades 8–12"], False),
    (6.75, 1.75, 6.0, 1.6, "2  Problem", ["Lack of efficiency, innovation and technological adoption in grades 8–12 education"], False),
    (0.6, 3.5, 6.0, 1.6, "3  Current alternative", ["Traditional education with teacher-led content and classroom; personalisation and unification of education"], False),
    (6.75, 3.5, 6.0, 1.6, "4  Possible technology capability", ["Technological accessibility and capability to implement AI for more efficient, personalised experience"], False),
    (0.6, 5.25, 12.15, 1.6, "5  Most important unresolved assumption", ["Gamified, engaging platform for self-learning, with regular oversight from educational staff "
                                                                         "to ensure the main content is taught. Now tested: students want it as an addition, not as self-learning that replaces lessons."], True),
], "B7", size=15)

out = sys.argv[1]
prs.save(out)
print("saved", out, len(prs.slides), "slides")
