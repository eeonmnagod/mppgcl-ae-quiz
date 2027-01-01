import json
import os
import random
from datetime import date, datetime
import streamlit as st

st.set_page_config(
    page_title="MPPGCL AE | GATE PYQ Mastery Quiz",
    page_icon="⚡",
    layout="centered",
)

HISTORY_FILE = "quiz_history.json"

BRANCH_OPTIONS = {
    "EE (Electrical)": "Electrical",
    "ME (Mechanical)": "Mechanical",
}

# GATE Previous-Year Reference Question Bank
# Levels: 1 = Easy, 2 = Medium, 3 = Hard
QUESTION_BANK = {
    "Electrical": [
        {
            "id": "EE1",
            "ref": "GATE EE – Network Theory",
            "level": 1,
            "question": "For a series RLC circuit at resonance, the impedance of the circuit is:",
            "options": ["Maximum and purely inductive", "Minimum and equal to R", "Zero", "Maximum and purely resistive"],
            "answer": "Minimum and equal to R",
            "explanation": "At resonance (ωL = 1/ωC), the reactive components cancel out, so Z = R (minimum possible impedance)."
        },
        {
            "id": "EE2",
            "ref": "GATE EE – Electrical Machines",
            "level": 1,
            "question": "The efficiency of a two-winding transformer is maximum when:",
            "options": ["Iron loss = 2 × Copper loss", "Copper loss = Iron loss", "Copper loss = 0", "Power factor is zero"],
            "answer": "Copper loss = Iron loss",
            "explanation": "Differentiating efficiency with respect to load current shows maximum efficiency occurs when variable (copper) loss equals constant (iron/core) loss."
        },
        {
            "id": "EE3",
            "ref": "GATE EE – Measurements",
            "level": 1,
            "question": "Creeping in a single-phase induction-type energy meter is prevented by:",
            "options": ["Using a shading band", "Drilling two diametrically opposite holes in the aluminium disc", "Increasing the braking magnet strength", "Using a series inductor"],
            "answer": "Drilling two diametrically opposite holes in the aluminium disc",
            "explanation": "Two opposite holes distort the eddy-current path when the hole passes under the pressure coil, locking the disc against slow rotation at no load."
        },
        {
            "id": "EE4",
            "ref": "GATE EE – Power Systems",
            "level": 2,
            "question": "In a load-flow study, which quantities are specified at a PV (generator) bus?",
            "options": ["P and Q", "V and δ", "P and |V|", "Q and |V|"],
            "answer": "P and |V|",
            "explanation": "At a voltage-controlled (PV) generator bus, active power (P) and voltage magnitude (|V|) are specified, while Q and δ are solved."
        },
        {
            "id": "EE5",
            "ref": "GATE EE – Electrical Machines",
            "level": 2,
            "question": "A 4-pole, 50 Hz, 3-phase induction motor runs at 1440 rpm. What is the frequency of the rotor current?",
            "options": ["1.5 Hz", "2 Hz", "3 Hz", "4 Hz"],
            "answer": "2 Hz",
            "explanation": "Synchronous speed Ns = 120×50/4 = 1500 rpm. Slip s = (1500 - 1440)/1500 = 0.04. Rotor frequency fr = s × f = 0.04 × 50 = 2 Hz."
        },
        {
            "id": "EE6",
            "ref": "GATE EE – Control Systems",
            "level": 2,
            "question": "A unity feedback system has an open-loop transfer function G(s) = K / [s(s + 2)]. The steady-state error for a unit step input is:",
            "options": ["0", "2 / K", "1 / (1 + K)", "Infinity"],
            "answer": "0",
            "explanation": "Because the system has one pole at the origin (Type-1), its position error constant Kp is infinite, making steady-state error for a unit step input 0."
        },
        {
            "id": "EE7",
            "ref": "GATE EE – Power Systems",
            "level": 3,
            "question": "The operating characteristic of a reactance relay is given by X ≤ X₀. In the impedance (R-X) plane, this characteristic is a:",
            "options": ["Circle passing through the origin", "Straight line parallel to the R-axis", "Straight line parallel to the X-axis", "Circle centered at the origin"],
            "answer": "Straight line parallel to the R-axis",
            "explanation": "X ≤ X₀ depends only on reactance and is independent of resistance R, forming a horizontal straight line parallel to the R-axis."
        },
        {
            "id": "EE8",
            "ref": "GATE EE – Power Electronics",
            "level": 3,
            "question": "In a single-phase full-wave controlled bridge rectifier with continuous inductive load current, the firing angle is α = 60° and peak supply voltage is Vm. The average output voltage is:",
            "options": ["Vm / π", "2Vm / π", "Vm / (2π)", "3Vm / π"],
            "answer": "Vm / π",
            "explanation": "Vdc = (2Vm / π) cos α. For α = 60°, cos 60° = 0.5, so Vdc = Vm / π."
        },
        {
            "id": "EE9",
            "ref": "GATE EE – Power Systems",
            "level": 3,
            "question": "In a 3-phase power system with N buses, P generator buses, and Q load buses (excluding 1 slack bus), the size of the Jacobian matrix in the Newton-Raphson load flow method is:",
            "options": ["(2Q + P) × (2Q + P)", "(N - 1) × (N - 1)", "2N × 2N", "(P + Q) × (P + Q)"],
            "answer": "(2Q + P) × (2Q + P)",
            "explanation": "Each load bus has 2 unknowns (|V|, δ) and each generator (PV) bus has 1 unknown (δ). Total unknowns = 2Q + P."
        },
        {
            "id": "EE10",
            "ref": "GATE EE – Electrical Machines",
            "level": 2,
            "question": "An over-excited synchronous motor running at no load operates as a:",
            "options": ["Synchronous inductor", "Synchronous condenser", "Induction generator", "Universal motor"],
            "answer": "Synchronous condenser",
            "explanation": "Over-exciting a synchronous motor makes it draw a leading current, supplying reactive power to the grid just like a capacitor bank."
        },
    ],
    "Mechanical": [
        {
            "id": "ME1",
            "ref": "GATE ME – Thermodynamics",
            "level": 1,
            "question": "A reversible adiabatic process is also known as an:",
            "options": ["Isobaric process", "Isothermal process", "Isentropic process", "Isochoric process"],
            "answer": "Isentropic process",
            "explanation": "For a reversible adiabatic process, dQ = 0, so entropy change dS = δQrev / T = 0, meaning entropy remains constant."
        },
        {
            "id": "ME2",
            "ref": "GATE ME – Strength of Materials",
            "level": 1,
            "question": "The ratio of lateral strain to linear (longitudinal) strain within the elastic limit is called:",
            "options": ["Young's modulus", "Bulk modulus", "Shear modulus", "Poisson's ratio"],
            "answer": "Poisson's ratio",
            "explanation": "Poisson's ratio (ν) is defined as the negative ratio of transverse (lateral) strain to axial (longitudinal) strain."
        },
        {
            "id": "ME3",
            "ref": "GATE ME – Fluid Mechanics",
            "level": 1,
            "question": "The dimensionless number representing the ratio of inertia force to viscous force is:",
            "options": ["Froude number", "Reynolds number", "Mach number", "Weber number"],
            "answer": "Reynolds number",
            "explanation": "Re = ρVD / μ is the ratio of inertial forces to viscous forces and determines whether flow is laminar or turbulent."
        },
        {
            "id": "ME4",
            "ref": "GATE ME – Heat Transfer",
            "level": 2,
            "question": "For a sphere of thermal conductivity k surrounded by a fluid with convective heat transfer coefficient h, the critical radius of insulation is:",
            "options": ["k / h", "2k / h", "h / k", "k / 2h"],
            "answer": "2k / h",
            "explanation": "Minimizing total thermal resistance for a sphere yields rc = 2k / h (twice the value for a cylinder, k / h)."
        },
        {
            "id": "ME5",
            "ref": "GATE ME – Theory of Machines",
            "level": 2,
            "question": "A planar mechanism has 4 links and 4 revolute pairs. According to Kutzbach criterion, its degree of freedom (DOF) is:",
            "options": ["0", "1", "2", "3"],
            "answer": "1",
            "explanation": "DOF = 3(L - 1) - 2J - H = 3(4 - 1) - 2(4) - 0 = 9 - 8 = 1 (a classic four-bar linkage)."
        },
        {
            "id": "ME6",
            "ref": "GATE ME – Manufacturing",
            "level": 2,
            "question": "In Taylor's tool life equation VTⁿ = C, the constant C represents:",
            "options": ["Cutting speed for 1 minute tool life", "Tool life for 1 m/min speed", "Feed rate at zero wear", "Shear angle"],
            "answer": "Cutting speed for 1 minute tool life",
            "explanation": "Substituting T = 1 minute into VTⁿ = C gives V = C."
        },
        {
            "id": "ME7",
            "ref": "GATE ME – Fluid Mechanics",
            "level": 3,
            "question": "For fully developed laminar flow between two stationary parallel plates, the ratio of maximum velocity to average velocity is:",
            "options": ["1.25", "1.5", "2.0", "2.5"],
            "answer": "1.5",
            "explanation": "Between parallel plates, u_max / u_avg = 3/2 = 1.5 (whereas for a circular pipe it is 2.0)."
        },
        {
            "id": "ME8",
            "ref": "GATE ME – Strength of Materials",
            "level": 3,
            "question": "A solid circular shaft of diameter D transmits torque T. If the diameter is doubled to 2D while keeping the maximum shear stress constant, the torque capacity increases by a factor of:",
            "options": ["2", "4", "8", "16"],
            "answer": "8",
            "explanation": "Torque capacity T = (π/16) τ_max D³, so T ∝ D³. Doubling D increases T by 2³ = 8 times."
        },
        {
            "id": "ME9",
            "ref": "GATE ME – Power Plant Engineering",
            "level": 2,
            "question": "Which modification to an ideal Rankine cycle increases its average temperature of heat addition by using turbine-bled steam to heat feedwater?",
            "options": ["Reheating", "Regeneration", "Superheating", "Subcooling"],
            "answer": "Regeneration",
            "explanation": "Regenerative feedwater heating bleeds steam from the turbine to preheat boiler feedwater, raising the mean temperature of heat addition and improving thermal efficiency."
        },
        {
            "id": "ME10",
            "ref": "GATE ME – I.C. Engines",
            "level": 3,
            "question": "In an air-standard Brayton cycle with pressure ratio rp and specific heat ratio γ, the thermal efficiency is:",
            "options": ["1 - rp^((1-γ)/γ)", "1 - rp^(γ-1)", "1 - 1/rp^(γ)", "1 - 1/rp"],
            "answer": "1 - rp^((1-γ)/γ)",
            "explanation": "For an ideal Brayton cycle, η = 1 - 1 / [rp^((γ-1)/γ)] = 1 - rp^((1-γ)/γ)."
        },
    ],
    "General Aptitude": [
        {
            "id": "GA1",
            "ref": "GATE GA – Quantitative",
            "level": 1,
            "question": "If 20% of a number is 45, what is 60% of the same number?",
            "options": ["90", "120", "135", "150"],
            "answer": "135",
            "explanation": "60% is three times 20%, so 3 × 45 = 135."
        },
        {
            "id": "GA2",
            "ref": "GATE GA – Quantitative",
            "level": 2,
            "question": "Two pipes A and B can fill a tank in 10 hours and 15 hours respectively. If both are opened together, how long will it take to fill the tank?",
            "options": ["5 hours", "6 hours", "7.5 hours", "8 hours"],
            "answer": "6 hours",
            "explanation": "Combined rate = 1/10 + 1/15 = 5/30 = 1/6 tank/hour, so time = 6 hours."
        },
        {
            "id": "GA3",
            "ref": "GATE GA – Analytical",
            "level": 2,
            "question": "Find the next term in the series: 3, 9, 27, 81, ?",
            "options": ["162", "216", "243", "324"],
            "answer": "243",
            "explanation": "Each term is multiplied by 3 (powers of 3): 81 × 3 = 243."
        },
        {
            "id": "GA4",
            "ref": "GATE GA – Quantitative",
            "level": 3,
            "question": "The probability of getting at least one head when a fair coin is tossed 3 times is:",
            "options": ["3/8", "1/2", "7/8", "5/8"],
            "answer": "7/8",
            "explanation": "P(at least one head) = 1 - P(all tails) = 1 - (1/2)³ = 1 - 1/8 = 7/8."
        },
        {
            "id": "GA5",
            "ref": "GATE GA – Verbal/Logic",
            "level": 1,
            "question": "A clock shows 3:00. What is the angle between the hour hand and the minute hand?",
            "options": ["60°", "75°", "90°", "120°"],
            "answer": "90°",
            "explanation": "At 3:00, the minute hand is at 12 and the hour hand is at 3, separated by 3/12 of 360° = 90°."
        },
    ],
}

MONTH_MAP = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}
MONTH_NAMES = {
    1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun",
    7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec",
}

LEVEL_LABELS = {1: "Easy", 2: "Medium", 3: "Hard"}
QUESTIONS_PER_SESSION = 5


def parse_dob_dd_mmm_yyyy(dob_text: str) -> date | None:
    """Parses DD-MMM-YYYY case-insensitively (e.g., 10-Nov-1990 or 10-nov-1990)."""
    parts = dob_text.strip().split("-")
    if len(parts) != 3:
        return None
    day_str, mon_str, year_str = (p.strip() for p in parts)
    if not (day_str.isdigit() and year_str.isdigit() and len(year_str) == 4):
        return None
    month = MONTH_MAP.get(mon_str.lower())
    if month is None:
        return None
    try:
        return date(int(year_str), month, int(day_str))
    except ValueError:
        return None


def format_dob_dd_mmm_yyyy(d: date) -> str:
    return f"{d.day:02d}-{MONTH_NAMES[d.month]}-{d.year:04d}"


def load_all_history() -> dict:
    if not os.path.exists(HISTORY_FILE):
        return {}
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def save_all_history(data: dict) -> None:
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    except OSError:
        pass


def make_user_key(name: str, dob_formatted: str, branch: str) -> str:
    clean_name = " ".join(name.strip().lower().split())
    return f"{clean_name}|{dob_formatted.lower()}|{branch.lower()}"


def record_user_attempt(
    user_key: str,
    display_name: str,
    dob_str: str,
    branch: str,
    q: dict,
    selected: str,
    is_correct: bool,
    retry_num: int,
) -> None:
    store = load_all_history()
    profile = store.setdefault(
        user_key,
        {
            "name": display_name.strip(),
            "dob": dob_str,
            "branch": branch,
            "history": [],
        },
    )
    profile["history"].append(
        {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "branch": branch,
            "id": q["id"],
            "ref": q["ref"],
            "level": q["level"],
            "question": q["question"],
            "selected": selected,
            "correct_answer": q["answer"],
            "is_correct": is_correct,
            "retry_num": retry_num,
            "explanation": q["explanation"],
        }
    )
    save_all_history(store)


def shuffle_options(options: list[str], previous: list[str] | None = None) -> list[str]:
    if len(options) <= 1:
        return list(options)
    shuffled = list(options)
    for _ in range(10):
        random.shuffle(shuffled)
        if previous is None or shuffled != previous:
            break
    return shuffled


def build_new_session(branch: str) -> None:
    pool = QUESTION_BANK[branch]
    k = min(QUESTIONS_PER_SESSION, len(pool))
    fresh_set = random.sample(pool, k)
    st.session_state.branch = branch
    st.session_state.session_total = k
    st.session_state.remaining = fresh_set
    st.session_state.mastered = []
    st.session_state.wrong_counts = {}
    st.session_state.option_orders = {}
    st.session_state.attempts = 0
    st.session_state.current_q = None
    st.session_state.current_options = []
    st.session_state.submitted = False
    st.session_state.last_correct = False
    st.session_state.last_selected = None
    st.session_state.difficulty = 1
    st.session_state.q_counter = 0
    pick_next_question(exclude_id=None)


def pick_next_question(exclude_id: str | None = None) -> None:
    if not st.session_state.remaining:
        st.session_state.current_q = None
        st.session_state.current_options = []
        return

    pool = [q for q in st.session_state.remaining if q["id"] != exclude_id]
    if not pool:
        pool = list(st.session_state.remaining)

    target = st.session_state.difficulty
    candidates = [q for q in pool if q["level"] == target]
    if not candidates:
        min_diff = min(abs(q["level"] - target) for q in pool)
        candidates = [q for q in pool if abs(q["level"] - target) == min_diff]

    chosen = random.choice(candidates)
    prev_order = st.session_state.option_orders.get(chosen["id"])

    if st.session_state.wrong_counts.get(chosen["id"], 0) > 0:
        options = shuffle_options(chosen["options"], previous=prev_order)
    else:
        options = prev_order if prev_order is not None else shuffle_options(chosen["options"])

    st.session_state.option_orders[chosen["id"]] = options
    st.session_state.current_q = chosen
    st.session_state.current_options = options
    st.session_state.submitted = False
    st.session_state.last_correct = False
    st.session_state.last_selected = None
    st.session_state.q_counter += 1


# Login Screen if not logged in
if "user_key" not in st.session_state:
    st.title("🔐 MPPGCL AE Adaptive Quiz — Login")
    st.caption("Sign in with your **Name**, **Date of Birth (DD-MMM-YYYY)**, and **Branch (EE / ME)**.")

    with st.form("login_form"):
        name_input = st.text_input("Full Name", placeholder="e.g., Pallav Kumar Swarnkar")
        dob_input = st.text_input("Date of Birth (DD-MMM-YYYY)", placeholder="e.g., 10-Nov-1990")
        branch_choice = st.radio(
            "Select Engineering Branch",
            list(BRANCH_OPTIONS.keys()),
            horizontal=True,
        )
        submitted_login = st.form_submit_button("Continue to Quiz", type="primary")

    if submitted_login:
        parsed_dob = parse_dob_dd_mmm_yyyy(dob_input)
        if not name_input.strip():
            st.warning("Please enter your Name to continue.")
        elif parsed_dob is None or parsed_dob > date.today():
            st.warning("Enter a valid Date of Birth in DD-MMM-YYYY format (e.g., 10-Nov-1990).")
        else:
            dob_formatted = format_dob_dd_mmm_yyyy(parsed_dob)
            selected_branch = BRANCH_OPTIONS[branch_choice]
            key = make_user_key(name_input, dob_formatted, selected_branch)
            store = load_all_history()
            existing_count = len(store.get(key, {}).get("history", []))
            st.session_state.user_key = key
            st.session_state.user_name = name_input.strip()
            st.session_state.user_dob = dob_formatted
            st.session_state.login_branch_label = branch_choice
            build_new_session(selected_branch)
            if existing_count > 0:
                st.toast(f"Welcome back! Loaded {existing_count} previous attempt(s) for {branch_choice}.")
            st.rerun()

    st.caption(
        "Note: On Streamlit Community Cloud, local JSON storage can reset after app restarts or redeploys. "
        "For permanent cloud history, connect Supabase, Google Sheets, or GitHub commits."
    )
    st.stop()

# Sidebar controls for logged-in user
st.sidebar.header("Candidate Profile")
st.sidebar.write(f"**Name:** {st.session_state.user_name}")
st.sidebar.write(f"**DOB:** {st.session_state.user_dob}")
st.sidebar.write(f"**Branch:** {st.session_state.login_branch_label}")

if st.sidebar.button("🚪 Logout / Switch User"):
    for k in list(st.session_state.keys()):
        del st.session_state[k]
    st.rerun()

st.sidebar.divider()
st.sidebar.header("MPPGCL AE Settings")
section_keys = list(QUESTION_BANK.keys())
selected_branch = st.sidebar.selectbox(
    "Select Syllabus Section",
    section_keys,
    index=section_keys.index(st.session_state.branch),
)
if selected_branch != st.session_state.branch:
    build_new_session(selected_branch)
    st.rerun()

if st.sidebar.button("🔄 New Random Set"):
    build_new_session(selected_branch)
    st.rerun()

st.title("⚡ MPPGCL AE Adaptive Quiz")
st.caption(
    f"Candidate: **{st.session_state.user_name}** ({st.session_state.login_branch_label}) | "
    f"Section: **{st.session_state.branch}** | Referenced from **GATE Previous Year Patterns**"
)

tab_quiz, tab_review = st.tabs(["📝 Adaptive Quiz", "📚 Review Previous Questions"])

with tab_quiz:
    mastered_count = len(st.session_state.mastered)
    total = st.session_state.session_total

    col1, col2, col3 = st.columns(3)
    col1.metric("Mastered", f"{mastered_count} / {total}")
    col2.metric("Target Difficulty", LEVEL_LABELS[st.session_state.difficulty])
    col3.metric("Session Attempts", st.session_state.attempts)

    st.progress(mastered_count / total if total > 0 else 0)
    st.divider()

    if not st.session_state.remaining and st.session_state.current_q is None:
        st.success("🎉 Congratulations! You answered every question in this set correctly.")
        st.write(f"**Section:** {st.session_state.branch} &nbsp;|&nbsp; **Total Attempts:** {st.session_state.attempts}")
        if st.button("Load a Fresh Question Set", type="primary"):
            build_new_session(st.session_state.branch)
            st.rerun()
    else:
        q = st.session_state.current_q
        retry_count = st.session_state.wrong_counts.get(q["id"], 0)
        retry_badge = f" &nbsp;|&nbsp; **Retry #{retry_count} (Options Shuffled)**" if retry_count > 0 else ""

        st.markdown(
            f"**Reference:** `{q['ref']}` &nbsp;|&nbsp; "
            f"**Question Level:** `{LEVEL_LABELS[q['level']]}` &nbsp;|&nbsp; "
            f"**Left to Master:** `{len(st.session_state.remaining)}`**{retry_badge}**"
        )
        st.subheader(q["question"])

        choice = st.radio(
            "Select one option:",
            st.session_state.current_options,
            index=None,
            key=f"q_{st.session_state.q_counter}_{q['id']}",
            disabled=st.session_state.submitted,
        )

        if not st.session_state.submitted:
            if st.button("Submit", type="primary"):
                if choice is None:
                    st.warning("Please select an option before submitting.")
                else:
                    is_correct = choice == q["answer"]
                    st.session_state.submitted = True
                    st.session_state.attempts += 1
                    st.session_state.last_selected = choice

                    record_user_attempt(
                        user_key=st.session_state.user_key,
                        display_name=st.session_state.user_name,
                        dob_str=st.session_state.user_dob,
                        branch=st.session_state.branch,
                        q=q,
                        selected=choice,
                        is_correct=is_correct,
                        retry_num=retry_count,
                    )

                    if is_correct:
                        st.session_state.last_correct = True
                        st.session_state.remaining = [
                            item for item in st.session_state.remaining if item["id"] != q["id"]
                        ]
                        st.session_state.mastered.append(q["id"])
                        if st.session_state.difficulty < 3:
                            st.session_state.difficulty += 1
                    else:
                        st.session_state.last_correct = False
                        st.session_state.wrong_counts[q["id"]] = retry_count + 1
                    st.rerun()
        else:
            if st.session_state.last_correct:
                st.success(
                    f"✅ Correct! Question mastered. Next target difficulty: "
                    f"**{LEVEL_LABELS[st.session_state.difficulty]}**."
                )
                st.info(f"**Explanation:** {q['explanation']}")
                if st.button("Next Question ➡️"):
                    pick_next_question(exclude_id=None)
                    st.rerun()
            else:
                st.error("❌ Incorrect. This question will be swapped for a new one and return later with shuffled options.")
                if st.button("Switch to New Question ➡️"):
                    pick_next_question(exclude_id=q["id"])
                    st.rerun()

with tab_review:
    store = load_all_history()
    user_history = store.get(st.session_state.user_key, {}).get("history", [])

    if not user_history:
        st.info("No previous questions recorded yet for this login profile. Answer a question in the quiz tab to start your log.")
    else:
        total_hist = len(user_history)
        correct_hist = sum(1 for item in user_history if item.get("is_correct"))
        r1, r2, r3 = st.columns(3)
        r1.metric("Total Past Attempts", total_hist)
        r2.metric("Correct", correct_hist)
        r3.metric("Accuracy", f"{(correct_hist / total_hist) * 100:.0f}%")

        filter_mode = st.selectbox(
            "Filter history",
            ["All Attempts", "Incorrect Only", "Correct Only"],
        )

        filtered = user_history
        if filter_mode == "Incorrect Only":
            filtered = [item for item in user_history if not item.get("is_correct")]
        elif filter_mode == "Correct Only":
            filtered = [item for item in user_history if item.get("is_correct")]

        for idx, item in enumerate(reversed(filtered), start=1):
            status = "✅ Correct" if item.get("is_correct") else "❌ Incorrect"
            header = f"{idx}. [{item.get('branch')}] {status} — {item.get('ref')} ({item.get('timestamp')})"
            with st.expander(header):
                st.write(f"**Question:** {item.get('question')}")
                st.write(f"**Your Answer:** {item.get('selected')}")
                st.write(f"**Correct Answer:** {item.get('correct_answer')}")
                st.write(f"**Retry #:** {item.get('retry_num', 0)}")
                st.info(f"**Explanation:** {item.get('explanation')}")
