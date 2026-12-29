
import streamlit as st

# ==========================================
# 1. WEBSITE DESIGN
# ==========================================

st.set_page_config(
    page_title="CareerAI - Discover Your Future",
    page_icon="🚀",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0b1026, #17143b, #251747);
    color: white;
}
/* Make all quiz questions readable on mobile */
.stApp label,
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stMarkdownContainer"] p,
.stApp .stSlider,
.stApp .stTextInput {
    color: #ffffff !important;
}

.stApp [data-testid="stWidgetLabel"] p {
    color: #ffffff !important;
}
h1, h2, h3 {
    color: #e9d5ff !important;
}
.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #db2777);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 24px;
    font-weight: bold;
}
.stButton > button:hover {
    color: white;
    border: 1px solid #e9d5ff;
}
.result-card {
    background: #211b45;
    border: 1px solid #7657bb;
    border-radius: 16px;
    padding: 20px;
    margin: 12px 0;
}
.hero {
    text-align: center;
    padding: 30px 10px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. AI KNOWLEDGE BASE
# ==========================================

SKILLS = {
    "coding": "Coding",
    "security": "Cybersecurity",
    "networking": "Networking",
    "design": "Design",
    "data": "Data Analysis",
    "problem": "Problem Solving",
    "business": "Business & Management",
    "creative": "Creativity & Communication"
}

# Each career has importance weights.
# Higher weight = more important interest.

CAREERS = {
    "Cybersecurity Analyst": {
        "icon": "🛡️",
        "weights": {"security": 5, "networking": 4, "problem": 4, "coding": 2},
        "difficulty": "Medium",
        "outlook": "Security is important across many industries.",
        "roadmap": ["Learn networking", "Study security basics", "Practice security labs"]
    },
    "Ethical Hacker": {
        "icon": "💻",
        "weights": {"security": 5, "networking": 4, "coding": 4, "problem": 5},
        "difficulty": "High",
        "outlook": "Specialized security-testing skills are useful.",
        "roadmap": ["Learn Linux", "Study networks", "Practice ethical hacking in legal labs"]
    },
    "Software Developer": {
        "icon": "👨‍💻",
        "weights": {"coding": 5, "problem": 5, "design": 2},
        "difficulty": "Medium",
        "outlook": "Software is needed in many sectors.",
        "roadmap": ["Learn Python", "Study data structures", "Build software projects"]
    },
    "Web Developer": {
        "icon": "🌐",
        "weights": {"coding": 5, "design": 4, "creative": 3},
        "difficulty": "Beginner to Medium",
        "outlook": "Websites and web applications remain widely used.",
        "roadmap": ["Learn HTML and CSS", "Learn JavaScript", "Build a website"]
    },
    "Mobile App Developer": {
        "icon": "📱",
        "weights": {"coding": 5, "design": 3, "problem": 4},
        "difficulty": "Medium",
        "outlook": "Mobile applications serve businesses and consumers.",
        "roadmap": ["Learn programming", "Explore Flutter", "Build a mobile app"]
    },
    "AI/ML Engineer": {
        "icon": "🤖",
        "weights": {"coding": 5, "data": 5, "problem": 5},
        "difficulty": "High",
        "outlook": "AI skills are relevant to developing intelligent systems.",
        "roadmap": ["Learn Python", "Study statistics", "Build a machine learning model"]
    },
    "Data Scientist": {
        "icon": "📊",
        "weights": {"data": 5, "coding": 4, "problem": 5},
        "difficulty": "High",
        "outlook": "Organizations use data to support decisions.",
        "roadmap": ["Learn statistics", "Practice Python", "Build data projects"]
    },
    "Data Analyst": {
        "icon": "📈",
        "weights": {"data": 5, "problem": 4, "business": 3},
        "difficulty": "Beginner to Medium",
        "outlook": "Data reporting and analysis support many industries.",
        "roadmap": ["Learn Excel", "Learn SQL", "Create Power BI dashboards"]
    },
    "UI/UX Designer": {
        "icon": "🎨",
        "weights": {"design": 5, "creative": 5, "problem": 3},
        "difficulty": "Beginner to Medium",
        "outlook": "Digital products need accessible, usable interfaces.",
        "roadmap": ["Learn Figma", "Study user experience", "Design an app prototype"]
    },
    "Graphic Designer": {
        "icon": "🖌️",
        "weights": {"design": 5, "creative": 5, "business": 2},
        "difficulty": "Beginner to Medium",
        "outlook": "Branding and visual communication remain useful.",
        "roadmap": ["Learn design principles", "Practice design tools", "Create a portfolio"]
    },
    "Network Engineer": {
        "icon": "🌍",
        "weights": {"networking": 5, "security": 3, "problem": 4},
        "difficulty": "Medium",
        "outlook": "Organizations need reliable network infrastructure.",
        "roadmap": ["Learn networking basics", "Study routing", "Practice Packet Tracer"]
    },
    "Cloud Engineer": {
        "icon": "☁️",
        "weights": {"networking": 4, "coding": 3, "security": 3, "problem": 4},
        "difficulty": "Medium to High",
        "outlook": "Cloud infrastructure supports modern applications.",
        "roadmap": ["Learn networking", "Explore cloud platforms", "Deploy a small application"]
    },
    "Business Analyst": {
        "icon": "💼",
        "weights": {"business": 5, "data": 4, "problem": 4, "creative": 3},
        "difficulty": "Medium",
        "outlook": "Organizations need people who connect business and technology.",
        "roadmap": ["Learn business analysis", "Practice Excel", "Study requirements gathering"]
    },
    "IT Project Manager": {
        "icon": "📋",
        "weights": {"business": 5, "creative": 4, "problem": 4, "networking": 2},
        "difficulty": "Medium to High",
        "outlook": "Technology teams need planning and coordination.",
        "roadmap": ["Study project management", "Learn Agile", "Manage a small team project"]
    },
    "Digital Marketing Specialist": {
        "icon": "📣",
        "weights": {"creative": 5, "business": 5, "data": 3, "design": 3},
        "difficulty": "Beginner to Medium",
        "outlook": "Businesses use digital channels to reach customers.",
        "roadmap": ["Learn marketing basics", "Study SEO", "Create a sample campaign"]
    }
}

# ==========================================
# 3. AI INFERENCE ENGINE
# ==========================================

def calculate_match(answers, weights):
    total = 0
    maximum = 0

    for skill, weight in weights.items():
        total += answers[skill] * weight
        maximum += 5 * weight

    return round(total / maximum * 100)


def rank_careers(answers):
    results = []

    for career, information in CAREERS.items():
        score = calculate_match(
            answers,
            information["weights"]
        )
        results.append((career, score))

    results.sort(key=lambda x: x[1], reverse=True)
    return results


def explain_career(career, answers):
    weights = CAREERS[career]["weights"]

    contributions = []

    for skill, weight in weights.items():
        contributions.append(
            (skill, answers[skill] * weight)
        )

    contributions.sort(
        key=lambda x: x[1],
        reverse=True
    )

    top_skills = [
        SKILLS[item[0]]
        for item in contributions[:2]
    ]

    return "Your strongest matching areas are " + " and ".join(top_skills) + "."


def find_personality(answers):
    categories = {
        "🕵️ The Tech Detective": answers["security"] + answers["networking"],
        "💻 The Code Creator": answers["coding"] + answers["problem"],
        "🎨 The Creative Visionary": answers["design"] + answers["creative"],
        "📊 The Data Explorer": answers["data"] + answers["problem"],
        "💼 The Future Leader": answers["business"] + answers["creative"]
    }

    return max(categories, key=categories.get)


# ==========================================
# 4. MAIN WEBSITE
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🚀 CareerAI</h1>
    <h2>Discover Your Future</h2>
    <p>Your intelligent career discovery companion</p>
</div>
""", unsafe_allow_html=True)

st.info("✨ Explore 15 careers | Discover your strengths | Compare your future")

tab1, tab2, tab3, tab4 = st.tabs([
    "📝 Career Quiz",
    "🏆 My Results",
    "⚔️ Career Battle",
    "🌍 Explore Careers"
])

# ==========================================
# TAB 1 - CAREER QUIZ
# ==========================================

with tab1:

    st.header("🧠 Discover Your Career Personality")

    st.write("Answer these 8 questions to find suitable careers.")

    name = st.text_input("What is your name?")

    answers = {}

    for skill, label in SKILLS.items():

        answers[skill] = st.slider(
            f"How interested are you in {label}?",
            min_value=1,
            max_value=5,
            value=3,
            key=skill
        )

    if st.button("✨ Reveal My Future"):

        results = rank_careers(answers)

        st.session_state["results"] = results
        st.session_state["answers"] = answers.copy()
        st.session_state["name"] = name

        st.success("Your CareerAI assessment is complete!")
        st.balloons()

        st.write("🏆 Open the My Results tab to discover your matches!")


# ==========================================
# TAB 2 - AI RESULTS
# ==========================================

with tab2:

    st.header("🏆 Your AI Career Results")

    if "results" not in st.session_state:

        st.warning("Complete the Career Quiz first.")

    else:

        results = st.session_state["results"]
        answers = st.session_state["answers"]
        student = st.session_state["name"]

        st.subheader(f"Welcome, {student or 'Future Professional'}!")

        personality = find_personality(answers)

        st.markdown(
            f"""
            <div class="result-card">
                <h2>✨ Your AI Personality</h2>
                <h2>{personality}</h2>
                <p>Your interests reveal your unique career direction.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.header("🎯 Your Top 3 Career Matches")

        for position, (career, score) in enumerate(results[:3], start=1):

            information = CAREERS[career]

            st.markdown(
                f"### {position}. {information['icon']} {career}"
            )

            st.progress(score / 100)

            st.write(f"**Interest Match: {score}%**")

            st.write(explain_career(career, answers))

            st.divider()

        best_career = results[0][0]

        st.header("🗺️ Your Personal Career Roadmap")

        st.success(f"Your top suggested career: {best_career}")

        steps = CAREERS[best_career]["roadmap"]

        for index, step in enumerate(steps, start=1):
            st.write(f"**Step {index}:** {step}")

        st.caption(
            "Scores indicate rule-based interest compatibility, "
            "not a prediction of career success."
        )


# ==========================================
# TAB 3 - CAREER BATTLE
# ==========================================

with tab3:

    st.header("⚔️ Career Battle Arena")

    st.write("Choose two careers and discover which fits you better!")

    career_names = list(CAREERS.keys())

    col1, col2 = st.columns(2)

    with col1:
        career1 = st.selectbox(
            "Choose Career 1",
            career_names,
            index=0
        )

    with col2:
        career2 = st.selectbox(
            "Choose Career 2",
            career_names,
            index=2
        )

    if st.button("⚡ Start Career Battle"):

        if career1 == career2:

            st.warning("Please choose two different careers.")

        else:

            info1 = CAREERS[career1]
            info2 = CAREERS[career2]

            st.subheader(
                f"{info1['icon']} {career1} VS {info2['icon']} {career2}"
            )

            left, right = st.columns(2)

            with left:

                st.markdown(f"### {career1}")

                st.write("**Learning Difficulty:**")
                st.write(info1["difficulty"])

                st.write("**Career Outlook:**")
                st.write(info1["outlook"])

                st.write("**Important Skills:**")

                for skill in info1["weights"]:
                    st.write("✅", SKILLS[skill])

            with right:

                st.markdown(f"### {career2}")

                st.write("**Learning Difficulty:**")
                st.write(info2["difficulty"])

                st.write("**Career Outlook:**")
                st.write(info2["outlook"])

                st.write("**Important Skills:**")

                for skill in info2["weights"]:
                    st.write("✅", SKILLS[skill])

            st.divider()

            st.header("🤖 AI Battle Verdict")

            if "answers" in st.session_state:

                answers = st.session_state["answers"]

                score1 = calculate_match(
                    answers, info1["weights"]
                )

                score2 = calculate_match(
                    answers, info2["weights"]
                )

                col_a, col_b = st.columns(2)

                with col_a:
                    st.metric(career1, f"{score1}%")

                with col_b:
                    st.metric(career2, f"{score2}%")

                if score1 > score2:
                    winner = career1

                elif score2 > score1:
                    winner = career2

                else:
                    winner = None

                if winner:
                    st.success(
                        f"🏆 {winner} is the better interest match for you!"
                    )
                else:
                    st.info(
                        "Both careers match your interests equally!"
                    )

                st.write(
                    "This verdict uses your quiz answers. "
                    "It does not claim one career has a better "
                    "job market or salary."
                )

            else:

                st.info(
                    "Complete your Career Quiz to unlock "
                    "a personalized battle verdict!"
                )

            st.caption(
                "Career outlook statements are general educational "
                "descriptions, not live market forecasts. "
                "Job opportunities vary by country and experience."
            )


# ==========================================
# TAB 4 - EXPLORE ALL CAREERS
# ==========================================

with tab4:

    st.header("🌍 Explore Your Career Universe")

    st.write("Discover all 15 career paths!")

    search = st.text_input(
        "🔎 Search for a career",
        placeholder="Search cybersecurity, AI, design..."
    )

    for career, information in CAREERS.items():

        if search.lower() in career.lower():

            with st.expander(
                f"{information['icon']} {career}"
            ):

                st.write("**Difficulty:**", information["difficulty"])

                st.write("**Career Outlook:**", information["outlook"])

                st.write("**Important Interests:**")

                for skill in information["weights"]:
                    st.write("•", SKILLS[skill])

                st.write("**Learning Roadmap:**")

                for index, step in enumerate(
                    information["roadmap"], start=1
                ):
                    st.write(f"{index}. {step}")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center>🚀 CareerAI | Rule-Based Expert System | AI Mini Project</center>",
    unsafe_allow_html=True
)
