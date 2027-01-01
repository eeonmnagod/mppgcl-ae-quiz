import random
import streamlit as st

st.set_page_config(
    page_title="MPPGCL AE Adaptive Practice",
    page_icon="⚡",
    layout="centered",
)

# Question Bank mapped to MPPGCL AE Syllabus (Levels: 1=Easy, 2=Medium, 3=Hard)
QUESTION_BANK = {
    "Electrical": {
        1: [
            {
                "topic": "Electric Circuits",
                "question": "Kirchhoff's Current Law (KCL) is a consequence of the conservation of:",
                "options": ["Energy", "Charge", "Momentum", "Magnetic flux"],
                "answer": "Charge",
                "explanation": "KCL states that the algebraic sum of currents entering a node equals the sum leaving it, which directly reflects conservation of electric charge."
            },
            {
                "topic": "Electrical Machines",
                "question": "A transformer works on the principle of:",
                "options": ["Self induction", "Mutual induction", "Fleming's left-hand rule", "Lorentz force"],
                "answer": "Mutual induction",
                "explanation": "Transformers transfer electrical energy between primary and secondary windings through a changing magnetic flux via Faraday's law of mutual induction."
            },
            {
                "topic": "Measurements",
                "question": "Which instrument is used to measure very high insulation resistance?",
                "options": ["Kelvin double bridge", "Megger", "Ammeter", "Wattmeter"],
                "answer": "Megger",
                "explanation": "A Megger (megaohmmeter) applies a high DC test voltage to measure insulation resistance in megaohms."
            },
        ],
        2: [
            {
                "topic": "Power Systems",
                "question": "In a 3-phase transmission line, transposition of conductors is primarily done to:",
                "options": ["Reduce corona loss", "Balance line inductance and capacitance", "Reduce skin effect", "Increase thermal rating"],
                "answer": "Balance line inductance and capacitance",
                "explanation": "Transposing conductors at regular intervals equalizes the mutual inductance and capacitance per phase, reducing unbalanced voltage drops and communication interference."
            },
            {
                "topic": "Electrical Machines",
                "question": "In a 3-phase induction motor running at a slip s, the rotor copper loss is equal to:",
                "options": ["s × Air-gap power", "(1 - s) × Air-gap power", "s² × Air-gap power", "Air-gap power / s"],
                "answer": "s × Air-gap power",
                "explanation": "Power transferred across the air gap (Pg) splits into rotor copper loss (s·Pg) and gross mechanical power developed ((1 - s)·Pg)."
            },
            {
                "topic": "Control Systems",
                "question": "A system has all its closed-loop poles strictly in the left half of the s-plane. The system is:",
                "options": ["Unstable", "Marginally stable", "Asymptotically stable", "Conditionally stable"],
                "answer": "Asymptotically stable",
                "explanation": "When all poles of a linear time-invariant system lie strictly in the left half of the s-plane (negative real parts), its natural response decays to zero over time."
            },
        ],
        3: [
            {
                "topic": "Switchgear & Protection",
                "question": "For a 3-phase synchronous generator, the most severe fault in terms of fault current magnitude is usually a:",
                "options": ["Single line-to-ground (SLG) fault", "Line-to-line (LL) fault", "Double line-to-ground (LLG) fault", "Three-phase symmetrical fault"],
                "answer": "Single line-to-ground (SLG) fault",
                "explanation": "Because the zero-sequence reactance (X0) of a solidly grounded generator is typically smaller than its positive-sequence reactance (X1), the SLG fault current can exceed the 3-phase fault current."
            },
            {
                "topic": "Power Electronics",
                "question": "In a single-phase full-wave controlled bridge rectifier feeding a purely inductive continuous-current load, the average output voltage is:",
                "options": ["(2Vm / π) cos α", "(Vm / π)(1 + cos α)", "(2Vm / π) sin α", "(Vm / 2π) cos α"],
                "answer": "(2Vm / π) cos α",
                "explanation": "For continuous conduction in a fully controlled 1-phase bridge rectifier, Vdc = (1/π) ∫[α to π+α] Vm sin(ωt) d(ωt) = (2Vm / π) cos α."
            },
            {
                "topic": "Power Systems",
                "question": "According to the Equal Area Criterion for transient stability, a system remains stable after a disturbance if:",
                "options": ["Accelerating area > Decelerating area", "Accelerating area ≤ Maximum available decelerating area", "Kinetic energy = Zero", "Load angle δ > 180°"],
                "answer": "Accelerating area ≤ Maximum available decelerating area",
                "explanation": "Stability requires the rotor to shed the excess kinetic energy gained during acceleration before crossing the critical clearing/maximum angle, meaning A1 ≤ A2(max)."
            },
        ],
    },
    "Mechanical": {
        1: [
            {
                "topic": "Thermodynamics",
                "question": "The Zeroth Law of Thermodynamics forms the basis for the measurement of:",
                "options": ["Pressure", "Temperature", "Internal energy", "Entropy"],
                "answer": "Temperature",
                "explanation": "The Zeroth Law defines thermal equilibrium and establishes the concept of temperature as a measurable property."
            },
            {
                "topic": "Fluid Mechanics",
                "question": "Bernoulli's equation is essentially a statement of conservation of:",
                "options": ["Mass", "Momentum", "Energy", "Angular momentum"],
                "answer": "Energy",
                "explanation": "For steady, incompressible, inviscid flow along a streamline, Bernoulli's equation expresses constant total energy (pressure + kinetic + potential head)."
            },
            {
                "topic": "Strength of Materials",
                "question": "Hooke's law holds good up to the:",
                "options": ["Yield point", "Elastic limit", "Proportional limit", "Ultimate tensile strength"],
                "answer": "Proportional limit",
                "explanation": "Stress is directly proportional to strain only up to the proportional limit, though elastic behavior continues slightly further to the elastic limit."
            },
        ],
        2: [
            {
                "topic": "Power Plant Engineering",
                "question": "In a steam power plant operating on a Rankine cycle, reheating of steam primarily:",
                "options": ["Increases turbine inlet pressure", "Increases dryness fraction at turbine exhaust", "Eliminates condenser requirement", "Reduces boiler feed pump work"],
                "answer": "Increases dryness fraction at turbine exhaust",
                "explanation": "Reheating steam between high-pressure and low-pressure turbines reduces moisture content in the final stages, preventing blade erosion while modestly improving thermal efficiency."
            },
            {
                "topic": "I.C. Engines",
                "question": "For the same compression ratio and heat rejection, which air-standard cycle has the highest thermal efficiency?",
                "options": ["Diesel cycle", "Dual cycle", "Otto cycle", "Brayton cycle"],
                "answer": "Otto cycle",
                "explanation": "At a fixed compression ratio, the Otto cycle adds all heat at constant volume (higher mean temperature of heat addition), giving it higher efficiency than Dual and Diesel cycles."
            },
            {
                "topic": "Theory of Machines",
                "question": "The primary function of a flywheel in an internal combustion engine is to:",
                "options": ["Control the mean speed with load variation", "Reduce cyclic fluctuation of speed within a cycle", "Balance primary reciprocating forces", "Prevent gear tooth interference"],
                "answer": "Reduce cyclic fluctuation of speed within a cycle",
                "explanation": "A flywheel stores excess energy during the power stroke and releases it during idle strokes to smooth out intra-cycle speed fluctuations."
            },
        ],
        3: [
            {
                "topic": "Heat Transfer",
                "question": "For a hollow cylinder of outer radius r₂, thermal conductivity k, and convective heat transfer coefficient h, the critical radius of insulation is:",
                "options": ["h / k", "k / h", "2k / h", "k / 2h"],
                "answer": "k / h",
                "explanation": "Differentiating total thermal resistance (conduction + convection) with respect to r₂ and setting it to zero yields rc = k/h for a cylinder (and 2k/h for a sphere)."
            },
            {
                "topic": "Strength of Materials",
                "question": "According to Euler's buckling theory, the effective length of a column with both ends fixed is:",
                "options": ["L", "2L", "L / √2", "L / 2"],
                "answer": "L / 2",
                "explanation": "With both ends fixed, the points of contraflexure occur at L/4 from each end, making the effective buckling length Le = L/2 and critical load 4 times that of a pinned-pinned column."
            },
            {
                "topic": "Fluid Mechanics",
                "question": "For fully developed laminar flow through a circular pipe, the friction factor (Darcy-Weisbach) f in terms of Reynolds number Re is:",
                "options": ["16 / Re", "32 / Re", "64 / Re", "0.316 / Re^0.25"],
                "answer": "64 / Re",
                "explanation": "The Darcy friction factor for laminar pipe flow is f = 64/Re (whereas the Fanning friction factor is 16/Re)."
            },
        ],
    },
    "General Awareness & Aptitude": {
        1: [
            {
                "topic": "General Aptitude",
                "question": "If a train travels 180 km in 3 hours, what is its speed in m/s?",
                "options": ["15 m/s", "16.67 m/s", "20 m/s", "25 m/s"],
                "answer": "16.67 m/s",
                "explanation": "Speed = 180 / 3 = 60 km/h. Converting to m/s: 60 × (5/18) = 16.67 m/s."
            },
            {
                "topic": "MP GK",
                "question": "Which thermal power station is located in Umaria district of Madhya Pradesh?",
                "options": ["Satpura TPS", "Sanjay Gandhi TPS (Birsinghpur)", "Amarkantak TPS", "Singaji TPS"],
                "answer": "Sanjay Gandhi TPS (Birsinghpur)",
                "explanation": "Sanjay Gandhi Thermal Power Station is operated by MPPGCL in Birsinghpur, Umaria district, Madhya Pradesh."
            },
        ],
        2: [
            {
                "topic": "General Aptitude",
                "question": "A can complete a job in 12 days and B can complete it in 18 days. How many days will they take working together?",
                "options": ["6.5 days", "7.2 days", "8 days", "9 days"],
                "answer": "7.2 days",
                "explanation": "Combined work rate = 1/12 + 1/18 = 5/36 job/day. Time = 36/5 = 7.2 days."
            },
            {
                "topic": "Reasoning",
                "question": "Find the next number in the series: 2, 6, 12, 20, 30, ?",
                "options": ["38", "40", "42", "44"],
                "answer": "42",
                "explanation": "The pattern is n(n + 1): 1×2=2, 2×3=6, 3×4=12, 4×5=20, 5×6=30, so next is 6×7 = 42."
            },
        ],
        3: [
            {
                "topic": "General Aptitude",
                "question": "The difference between compound interest and simple interest on ₹10,000 for 2 years at 8% per annum compounded annually is:",
                "options": ["₹54", "₹60", "₹64", "₹72"],
                "answer": "₹64",
                "explanation": "For 2 years, CI - SI = P × (r/100)² = 10000 × (0.08)² = 10000 × 0.0064 = ₹64."
            },
            {
                "topic": "General Aptitude",
                "question": "In how many ways can 5 engineers be seated in a row if 2 specific engineers must always sit together?",
                "options": ["24", "36", "48", "60"],
                "answer": "48",
                "explanation": "Treat the 2 engineers as one unit: 4 units can be arranged in 4! = 24 ways, and the 2 engineers can swap places in 2! = 2 ways. Total = 24 × 2 = 48."
            },
        ],
    },
}

LEVEL_LABELS = {1: "Easy", 2: "Medium", 3: "Hard"}

# Initialize session state
def init_state():
    defaults = {
        "branch": "Electrical",
        "difficulty": 1,
        "score": 0,
        "attempted": 0,
        "current_q": None,
        "used_questions": set(),
        "submitted": False,
        "last_correct": False,
        "finished": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

def pick_next_question():
    branch = st.session_state.branch
    level = st.session_state.difficulty
    pool = [
        q for q in QUESTION_BANK[branch][level]
        if q["question"] not in st.session_state.used_questions
    ]
    # If current level exhausted, check other levels before finishing
    if not pool:
        for alt_level in (level, 1, 2, 3):
            alt_pool = [
                q for q in QUESTION_BANK[branch][alt_level]
                if q["question"] not in st.session_state.used_questions
            ]
            if alt_pool:
                st.session_state.difficulty = alt_level
                pool = alt_pool
                break

    if not pool:
        st.session_state.current_q = None
        st.session_state.finished = True
    else:
        q = random.choice(pool)
        st.session_state.current_q = q
        st.session_state.used_questions.add(q["question"])
        st.session_state.submitted = False
        st.session_state.last_correct = False

def reset_quiz(new_branch):
    st.session_state.branch = new_branch
    st.session_state.difficulty = 1
    st.session_state.score = 0
    st.session_state.attempted = 0
    st.session_state.used_questions = set()
    st.session_state.submitted = False
    st.session_state.last_correct = False
    st.session_state.finished = False
    pick_next_question()

init_state()

# Sidebar controls
st.sidebar.header("MPPGCL AE Settings")
selected_branch = st.sidebar.selectbox(
    "Select Syllabus Section",
    list(QUESTION_BANK.keys()),
    index=list(QUESTION_BANK.keys()).index(st.session_state.branch),
)
if selected_branch != st.session_state.branch:
    reset_quiz(selected_branch)
    st.rerun()

if st.sidebar.button("Restart Quiz"):
    reset_quiz(selected_branch)
    st.rerun()

# Load first question if empty
if st.session_state.current_q is None and not st.session_state.finished:
    pick_next_question()

# Header & Status Metrics
st.title("⚡ MPPGCL AE Adaptive Quiz")
st.caption(f"Syllabus Section: **{st.session_state.branch}** | No negative marking (official CBT pattern)")

col1, col2, col3 = st.columns(3)
col1.metric("Difficulty Level", LEVEL_LABELS[st.session_state.difficulty])
col2.metric("Score", f"{st.session_state.score} / {st.session_state.attempted}")
accuracy = (
    f"{(st.session_state.score / st.session_state.attempted) * 100:.0f}%"
    if st.session_state.attempted > 0
    else "—"
)
col3.metric("Accuracy", accuracy)

st.divider()

# Quiz Body
if st.session_state.finished:
    st.success("🎉 You have completed all available questions in this section!")
    st.write(f"**Final Score:** {st.session_state.score} / {st.session_state.attempted}")
    if st.button("Start Again"):
        reset_quiz(st.session_state.branch)
        st.rerun()
else:
    q = st.session_state.current_q
    st.markdown(f"**Topic:** `{q['topic']}` &nbsp;|&nbsp; **Level:** `{LEVEL_LABELS[st.session_state.difficulty]}`")
    st.subheader(q["question"])

    choice = st.radio(
        "Choose one option:",
        q["options"],
        index=None,
        key=f"radio_{st.session_state.attempted}",
        disabled=st.session_state.submitted,
    )

    if not st.session_state.submitted:
        if st.button("Submit", type="primary"):
            if choice is None:
                st.warning("Please select an option before submitting.")
            else:
                st.session_state.submitted = True
                st.session_state.attempted += 1
                if choice == q["answer"]:
                    st.session_state.score += 1
                    st.session_state.last_correct = True
                    # Increase difficulty level up to Hard (3)
                    if st.session_state.difficulty < 3:
                        st.session_state.difficulty += 1
                else:
                    st.session_state.last_correct = False
                st.rerun()
    else:
        if st.session_state.last_correct:
            st.success(f"✅ Correct! Difficulty for the next question is now **{LEVEL_LABELS[st.session_state.difficulty]}**.")
            st.info(f"**Explanation:** {q['explanation']}")
        else:
            st.error(f"❌ Incorrect. The correct answer is **{q['answer']}**.")
            st.write(f"**Difficulty stays at:** {LEVEL_LABELS[st.session_state.difficulty]}")

        if st.button("Next Question ➡️"):
            pick_next_question()
            st.rerun()