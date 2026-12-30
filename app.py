"""CareerAI: educational rule-based career guide + Markov / HMM demonstrations."""
import streamlit as st

st.set_page_config(page_title="CareerAI | Discover Your Future", page_icon="🚀", layout="wide")
st.markdown("""
<style>
.stApp {background: linear-gradient(125deg,#0c1027,#21183e 65%,#14233e);color:#f7f4ff}
h1,h2,h3 {color:#eee0ff!important}
.block-container {padding-top:2rem;max-width:1150px}
.stButton > button[kind="primary"] {background:linear-gradient(90deg,#7c3aed,#d9469b);border:0;color:white}
.hero {background:linear-gradient(105deg,#393078,#682b76);padding:27px;border-radius:22px;margin-bottom:14px}
.hero h1 {margin:0;color:white!important}.hero p{color:#f0e7ff}
.small-note {color:#cfc6e4;font-size:0.9rem}
</style>
""", unsafe_allow_html=True)

SKILLS = {
    "coding": "Coding", "security": "Cybersecurity", "networking": "Networking",
    "design": "Design", "data": "Data Analysis", "problem": "Problem Solving",
    "business": "Business & Management", "creative": "Creativity & Communication",
}

# Each weight is a *teaching assumption*, not a learned employment statistic.
CAREERS = {
    "Cybersecurity Analyst": ("🛡️", {"security":5,"networking":4,"problem":4,"coding":2}, "Medium", "Security operations and defense", ["Learn networking fundamentals","Study security basics","Try beginner defensive security labs"]),
    "Ethical Hacker": ("🔐", {"security":5,"networking":4,"coding":4,"problem":5}, "High", "Authorized penetration testing", ["Learn Linux and networking","Study web security","Practice only in legal training labs"]),
    "Software Developer": ("💻", {"coding":5,"problem":5,"design":2}, "Medium", "Building applications and tools", ["Learn Python","Practice data structures","Build a small application"]),
    "Web Developer": ("🌐", {"coding":5,"design":4,"creative":3}, "Medium", "Websites and web applications", ["Learn HTML/CSS","Learn JavaScript","Make a portfolio website"]),
    "Mobile App Developer": ("📱", {"coding":5,"design":3,"problem":4}, "Medium", "Mobile-first software products", ["Learn basic programming","Try Flutter","Build a simple mobile app"]),
    "AI/ML Engineer": ("🤖", {"coding":5,"data":5,"problem":5}, "High", "Developing machine learning solutions", ["Learn Python","Study statistics","Train a beginner ML model"]),
    "Data Scientist": ("🔬", {"data":5,"coding":4,"problem":5}, "High", "Data-based models and analysis", ["Learn statistics","Practice pandas","Analyze a public dataset"]),
    "Data Analyst": ("📊", {"data":5,"problem":4,"business":3}, "Medium", "Dashboards and insights", ["Learn spreadsheets","Learn SQL","Create a dashboard"]),
    "UI/UX Designer": ("🎨", {"design":5,"creative":5,"problem":3}, "Medium", "Usable digital experiences", ["Learn Figma","Study user research","Prototype an app"]),
    "Graphic Designer": ("🖌️", {"design":5,"creative":5,"business":2}, "Medium", "Visual communication", ["Study visual design","Practice design tools","Build a portfolio"]),
    "Network Engineer": ("🌍", {"networking":5,"security":3,"problem":4}, "Medium", "Computer network infrastructure", ["Study TCP/IP","Learn routing","Practice Packet Tracer"]),
    "Cloud Engineer": ("☁️", {"networking":4,"coding":3,"security":3,"problem":4}, "High", "Cloud-based infrastructure", ["Learn networking","Explore cloud services","Deploy a small app"]),
    "Business Analyst": ("💼", {"business":5,"data":4,"problem":4,"creative":3}, "Medium", "Connecting business needs to solutions", ["Learn requirements analysis","Practice spreadsheets","Document a sample process"]),
    "IT Project Manager": ("📋", {"business":5,"creative":4,"problem":4,"networking":2}, "High", "Planning and coordinating teams", ["Study Agile","Learn project planning","Lead a small group project"]),
    "Digital Marketing Specialist": ("📣", {"creative":5,"business":5,"data":3,"design":3}, "Medium", "Online marketing and campaigns", ["Learn marketing basics","Explore SEO","Plan a sample campaign"]),
}


def match_score(answers, weights):
    """Return 0..100 compatibility for a career, assuming ratings 1..5."""
    weighted_sum = sum(answers[k] * weight for k, weight in weights.items())
    maximum = 5 * sum(weights.values())
    return round(100 * weighted_sum / maximum)


def rank_careers(answers):
    return sorted(
        [(name, match_score(answers, info[1])) for name, info in CAREERS.items()],
        key=lambda pair: pair[1], reverse=True,
    )


def personality(answers):
    groups = {
        "🕵️ Tech Detective": answers["security"] + answers["networking"],
        "💻 Code Creator": answers["coding"] + answers["problem"],
        "🎨 Creative Visionary": answers["design"] + answers["creative"],
        "📊 Data Explorer": answers["data"] + answers["problem"],
        "💼 Future Leader": answers["business"] + answers["creative"],
    }
    return max(groups, key=groups.get)


def explain_match(answers, weights):
    top = sorted(weights, key=lambda k: answers[k] * weights[k], reverse=True)[:2]
    return "Strong contributions from: " + ", ".join(SKILLS[k] for k in top)

# MARKOV CHAIN. Row i is P(next state j | current state i).
FIELDS = ["Software", "AI & Data", "Cybersecurity", "Networking", "Design"]
TRANSITIONS = [
    [0.50, 0.30, 0.10, 0.05, 0.05],
    [0.15, 0.65, 0.10, 0.05, 0.05],
    [0.10, 0.10, 0.65, 0.10, 0.05],
    [0.15, 0.10, 0.20, 0.50, 0.05],
    [0.15, 0.05, 0.05, 0.05, 0.70],
]


def markov_distribution(start, steps):
    distribution = [1.0 if s == start else 0.0 for s in FIELDS]
    for _ in range(steps):
        distribution = [
            sum(distribution[i] * TRANSITIONS[i][j] for i in range(len(FIELDS)))
            for j in range(len(FIELDS))
        ]
    return distribution

# HMM. Hidden states are broad *interest themes*, not careers or diagnoses.
HIDDEN = ["Security-minded", "Data-minded", "Creative-minded"]
OBS = ["Security activity", "Data activity", "Creative activity"]
PRIOR = [1/3, 1/3, 1/3]
HMM_TRANS = [
    [0.75, 0.15, 0.10],
    [0.15, 0.75, 0.10],
    [0.15, 0.15, 0.70],
]
# Emission row i: P(observed activity j | hidden interest state i).
EMISSION = [
    [0.75, 0.15, 0.10],
    [0.10, 0.80, 0.10],
    [0.10, 0.15, 0.75],
]


def hmm_filter(observations):
    """Forward filtering: posterior state distribution for each observation."""
    current = PRIOR[:]
    history = []
    for time, ob in enumerate(observations):
        predicted = PRIOR[:] if time == 0 else [
            sum(current[i] * HMM_TRANS[i][j] for i in range(len(HIDDEN)))
            for j in range(len(HIDDEN))
        ]
        obs_index = OBS.index(ob)
        likelihood = [predicted[j] * EMISSION[j][obs_index] for j in range(len(HIDDEN))]
        total = sum(likelihood)
        current = [x / total for x in likelihood]
        history.append(current[:])
    return history


def hmm_viterbi(observations):
    """Most likely *whole sequence* of hidden states, via dynamic programming."""
    first_obs = OBS.index(observations[0])
    scores = [PRIOR[j] * EMISSION[j][first_obs] for j in range(len(HIDDEN))]
    backpointers = []
    for observation in observations[1:]:
        obs_index = OBS.index(observation)
        new_scores = []
        pointers = []
        for j in range(len(HIDDEN)):
            candidates = [scores[i] * HMM_TRANS[i][j] for i in range(len(HIDDEN))]
            best_previous = max(range(len(HIDDEN)), key=lambda i: candidates[i])
            new_scores.append(candidates[best_previous] * EMISSION[j][obs_index])
            pointers.append(best_previous)
        scores = new_scores
        backpointers.append(pointers)
    final = max(range(len(HIDDEN)), key=lambda j: scores[j])
    path = [final]
    for pointers in reversed(backpointers):
        path.append(pointers[path[-1]])
    return [HIDDEN[j] for j in reversed(path)]

st.markdown('<div class="hero"><h1>🚀 CareerAI</h1><p>Discover Your Future · Explore 15 careers · Learn AI with real algorithms</p></div>', unsafe_allow_html=True)
st.caption("Educational demonstration: career weights and probability matrices are illustrative, not validated career forecasts.")
quiz, results_tab, battle, explore, markov, hmm = st.tabs([
    "📝 Career Quiz", "🏆 My Results", "⚔️ Career Battle", "🌍 Explore Careers",
    "🔮 Markov Simulator", "🧠 Hidden Markov Model",
])

with quiz:
    st.header("Discover your career interests")
    st.write("Give each interest a rating from 1 (low) to 5 (high).")
    with st.form("career_form"):
        name = st.text_input("Your name (optional)")
        answers = {skill: st.slider(label, 1, 5, 3, key="question_" + skill)
                   for skill, label in SKILLS.items()}
        submitted = st.form_submit_button("✨ Reveal my career matches", type="primary")
    if submitted:
        st.session_state["answers"] = answers.copy()
        st.session_state["name"] = name.strip()
        st.session_state["ranked"] = rank_careers(answers)
        st.success("Assessment complete! Open the My Results tab.")
        st.balloons()

with results_tab:
    st.header("Your career discovery report")
    if "ranked" not in st.session_state:
        st.info("Please complete the Career Quiz first.")
    else:
        a = st.session_state["answers"]
        st.subheader("✨ " + personality(a))
        st.write("Hello, " + (st.session_state["name"] or "Future Professional") + "!")
        for index, (career, score) in enumerate(st.session_state["ranked"][:3], 1):
            icon, weights, difficulty, about, roadmap = CAREERS[career]
            with st.container(border=True):
                st.subheader(f"#{index} {icon} {career}")
                st.progress(score / 100)
                st.write(f"**Interest compatibility: {score}%**")
                st.write(explain_match(a, weights))
                st.caption(about)
        best = st.session_state["ranked"][0][0]
        st.subheader("🗺️ Three-step learning roadmap: " + best)
        for i, step in enumerate(CAREERS[best][4], 1):
            st.write(f"{i}. {step}")
        st.caption("This is a project-defined match score, not the probability of career success.")

with battle:
    st.header("⚔️ Career Battle")
    st.write("Choose any two careers and compare skills, difficulty and your interest fit.")
    names = list(CAREERS)
    c1, c2 = st.columns(2)
    with c1:
        first = st.selectbox("Career A", names, index=0)
    with c2:
        second = st.selectbox("Career B", names, index=2)
    if first == second:
        st.warning("Please choose two different careers.")
    else:
        left, right = st.columns(2)
        for column, career in [(left, first), (right, second)]:
            icon, weights, difficulty, about, roadmap = CAREERS[career]
            with column:
                with st.container(border=True):
                    st.subheader(f"{icon} {career}")
                    st.write("**Difficulty:** " + difficulty)
                    st.write("**Work area:** " + about)
                    st.write("**Relevant interests:** " + ", ".join(SKILLS[k] for k in weights))
                    if "answers" in st.session_state:
                        score = match_score(st.session_state["answers"], weights)
                        st.metric("Your interest match", f"{score}%")
        if "answers" in st.session_state:
            a = st.session_state["answers"]
            score_a = match_score(a, CAREERS[first][1])
            score_b = match_score(a, CAREERS[second][1])
            if score_a > score_b:
                st.success(f"For your questionnaire, **{first}** has the higher compatibility score.")
            elif score_b > score_a:
                st.success(f"For your questionnaire, **{second}** has the higher compatibility score.")
            else:
                st.info("Both have equal compatibility scores based on your answers.")
        else:
            st.info("Complete the quiz for a personalized battle result.")
        st.caption("This is NOT a live salary, job-market or future-scope ranking. Verify country-specific labor data separately.")

with explore:
    st.header("🌍 Explore all 15 careers")
    search = st.text_input("Search by career name")
    for career, (icon, weights, difficulty, about, roadmap) in CAREERS.items():
        if search.lower() not in career.lower():
            continue
        with st.expander(f"{icon} {career}"):
            st.write("**Difficulty:** " + difficulty)
            st.write("**Area:** " + about)
            st.write("**Interests:** " + ", ".join(SKILLS[k] for k in weights))
            st.write("**Beginner roadmap:**")
            for i, step in enumerate(roadmap, 1):
                st.write(f"{i}. {step}")

with markov:
    st.header("🔮 Markov Chain: Possible Career Directions")
    st.write("An educational *simulation* of movement between broad career fields.")
    field = st.selectbox("Starting field", FIELDS)
    steps = st.slider("Number of transitions", 1, 6, 2)
    distribution = markov_distribution(field, steps)
    st.write(f"**Distribution after {steps} transition(s)**")
    for label, probability in sorted(zip(FIELDS, distribution), key=lambda x: -x[1]):
        st.write(f"{label}: **{probability * 100:.1f}%**")
        st.progress(probability)
    with st.expander("Show example transition matrix"):
        st.dataframe({"From state": FIELDS, **{
            FIELDS[j]: [TRANSITIONS[i][j] for i in range(len(FIELDS))]
            for j in range(len(FIELDS))
        }}, hide_index=True)
    st.info("The transition probabilities are invented for demonstrating the Markov algorithm. They do not predict real job changes.")

with hmm:
    st.header("🧠 Hidden Markov Model: Discover a Hidden Interest Theme")
    st.write("Imagine a student does three activities over time. The activities are **observed**; their underlying interest theme is **hidden**.")
    st.write("Pick the student's activity in each of three sessions:")
    cols = st.columns(3)
    choices = []
    defaults = [0, 1, 1]
    for index, column in enumerate(cols):
        with column:
            choices.append(st.selectbox(f"Session {index + 1}", OBS, index=defaults[index], key=f"hmm_{index}"))
    history = hmm_filter(choices)
    path = hmm_viterbi(choices)
    st.subheader("Forward algorithm: belief after each activity")
    for i, distribution in enumerate(history, 1):
        with st.container(border=True):
            st.write(f"**After session {i}: {choices[i-1]}**")
            for state, probability in zip(HIDDEN, distribution):
                st.write(f"{state}: {probability * 100:.1f}%")
                st.progress(probability)
    st.subheader("Viterbi algorithm: most likely hidden-state sequence")
    st.write(" → ".join(path))
    with st.expander("What probabilities does this model use?"):
        st.write("Initial probabilities: equal (1/3) for each hidden state.")
        st.write("Transition matrix (between hidden states):")
        st.dataframe({"Hidden state": HIDDEN, **{HIDDEN[j]: [HMM_TRANS[i][j] for i in range(3)] for j in range(3)}}, hide_index=True)
        st.write("Emission matrix (activity likelihood given a hidden state):")
        st.dataframe({"Hidden state": HIDDEN, **{OBS[j]: [EMISSION[i][j] for i in range(3)] for j in range(3)}}, hide_index=True)
    st.info("This HMM is an educational example with invented probabilities. It is not a validated psychological test and does not learn from the quiz.")

st.divider()
st.caption("CareerAI • Rule-Based Expert System + Markov Chain + Hidden Markov Model • Educational mini-project")
