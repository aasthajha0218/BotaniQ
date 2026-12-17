
import streamlit as st
import html

from knowledge_base import PLANTS, SYMPTOMS
from symptom_catalog import (
    SYMPTOM_CATALOG,
    get_all_symptoms
)
from expert_system import diagnose_plant
from environment_analyzer import analyze_environment
from image_analyzer import analyze_image
from plant_care import render_plant_care
from treatment_engine import render_treatment_recommendations


# ==========================================================
# BOTANIQ — PLANT INTELLIGENCE
# ==========================================================

st.set_page_config(
    page_title="BotaniQ — Plant Intelligence",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================================
# SYMPTOM DATABASE INTEGRATION
# ==========================================================

ALL_SYMPTOMS = get_all_symptoms()

# Preserve old symptoms and their labels.
# Add new symptoms without creating duplicate keys.

COMBINED_SYMPTOMS = dict(SYMPTOMS)

for key, details in ALL_SYMPTOMS.items():
    COMBINED_SYMPTOMS[key] = details["label"]


# ==========================================================
# BOTANIQ — LUSH BOTANICAL GREENS DESIGN SYSTEM
# ==========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Cormorant+Garamond:wght@500;600;700&display=swap');

:root {
  --forest:#173D2B; --forest-deep:#102F22; --emerald:#286447;
  --leaf:#4F805C; --sage:#AFC7A5; --mint:#E5F0E5;
  --ivory:#FBFCF5; --line:#D8E5D5; --ink:#263D30;
  --muted:#718276; --gold:#D5BD78;
}
.stApp {
  background:
    radial-gradient(ellipse at 5% 5%,rgba(190,220,183,.40),transparent 32%),
    radial-gradient(ellipse at 95% 18%,rgba(220,239,219,.70),transparent 30%),
    linear-gradient(145deg,#F8FBF4 0%,#EDF5EA 52%,#F8FBF5 100%) !important;
  color:var(--ink); font-family:'DM Sans',sans-serif;
}
.block-container {max-width:1240px!important;padding-top:1.2rem!important;padding-bottom:4.5rem!important}
[data-testid="stHeader"] {background:rgba(248,251,244,.84)!important;backdrop-filter:blur(12px)}
#MainMenu,footer {visibility:hidden}
.brandbar {display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid rgba(67,112,77,.20);padding:10px 2px 22px;margin-bottom:30px}
.brandname {font-family:'Cormorant Garamond','Playfair Display',serif;font-size:38px;font-weight:700;color:var(--forest);letter-spacing:-.8px}
.brandname span {color:var(--leaf)}
.brandtag {color:#718777;font-size:10px;letter-spacing:3px}
.hero {
 position:relative;overflow:hidden;
 background:radial-gradient(ellipse at 86% 12%,rgba(171,211,158,.25),transparent 32%),
 radial-gradient(ellipse at 76% 100%,rgba(99,153,111,.24),transparent 38%),
 linear-gradient(118deg,#153C2A 0%,#24583B 52%,#47784E 100%)!important;
 border:1px solid rgba(232,247,225,.32);border-radius:32px;padding:56px 58px 52px;
 margin-bottom:30px;box-shadow:0 24px 55px rgba(28,77,48,.16),inset 0 1px rgba(255,255,255,.12)
}
.hero:before {content:'❧';position:absolute;right:5%;top:-75px;color:rgba(231,247,218,.12);font:300px/1 Georgia,serif;transform:rotate(-20deg);pointer-events:none}
.hero:after {content:'✿';position:absolute;right:20%;bottom:-120px;color:rgba(219,241,207,.09);font:330px/1 Georgia,serif;pointer-events:none}
.hero-kicker {color:#D6E9B8;font-size:10px;font-weight:700;letter-spacing:4px;position:relative;z-index:1}
.hero h1 {font-family:'Cormorant Garamond','Playfair Display',serif;color:#FBFFF5;font-size:clamp(46px,6vw,74px);line-height:1;letter-spacing:-1.6px;margin:18px 0 14px;position:relative;z-index:1}
.hero h1 em {color:#CBE5B9}
.hero p {color:#E7F1E3;font-size:15px;line-height:1.85;max-width:680px;position:relative;z-index:1}
.hero-note {display:inline-block;color:#EAF4E2;background:rgba(238,250,228,.08);border:1px solid rgba(223,243,211,.38);border-radius:30px;padding:9px 16px;font-size:10px;letter-spacing:1px;margin-top:12px;position:relative;z-index:1}
.feature,.result,div[data-testid="stVerticalBlockBorderWrapper"] {background:rgba(251,253,247,.92)!important;border:1px solid var(--line)!important;border-radius:20px!important;box-shadow:0 9px 25px rgba(40,86,52,.06)!important}
.feature {min-height:130px;padding:23px 15px;text-align:center;transition:transform .2s ease,box-shadow .2s ease}
.feature:hover {transform:translateY(-3px);box-shadow:0 14px 28px rgba(40,86,52,.11)!important}
.feature-icon {color:var(--leaf);font-size:27px;margin-bottom:8px}
.feature-title {color:var(--forest);font-weight:700;font-size:14px}
.feature-sub,.section-description,.small-muted {color:var(--muted)}
.eyebrow {color:#62866A;font-size:10px;font-weight:700;letter-spacing:2.6px;margin-bottom:7px}
.section-heading {color:var(--forest);font-family:'Cormorant Garamond','Playfair Display',serif;font-size:clamp(31px,3.5vw,41px);font-weight:600;letter-spacing:-.4px}
.section-description {font-size:13px;line-height:1.75}
.stButton>button,[data-testid="stFormSubmitButton"]>button {
 background:linear-gradient(110deg,#1D5638,#39734B)!important;color:#F8FFF5!important;
 border:1px solid rgba(255,255,255,.18)!important;border-radius:13px!important;
 min-height:48px;font-weight:700;box-shadow:0 7px 16px rgba(31,91,54,.15);transition:all .2s ease
}
.stButton>button:hover,[data-testid="stFormSubmitButton"]>button:hover {background:linear-gradient(110deg,#123B28,#286044)!important;border-color:#AFCF9F!important;transform:translateY(-1px)}
.stTextInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"]>div,
.stMultiSelect div[data-baseweb="select"]>div,.stNumberInput input {background:#FCFFF9!important;color:var(--ink)!important;border-color:#D1E0D0!important;border-radius:11px!important}
.stCheckbox label,.stRadio label {color:var(--ink)!important}
.stTabs [data-baseweb="tab-list"] {gap:8px;border-bottom:1px solid var(--line)}
.stTabs [data-baseweb="tab"] {color:var(--muted);background:transparent;border-radius:10px 10px 0 0}
.stTabs [aria-selected="true"] {color:var(--forest)!important;border-bottom-color:var(--leaf)!important}
.care {background:linear-gradient(100deg,#E8F2E5,#F1F7EC);border-left:3px solid #78A47A;border-radius:5px 12px 12px 5px;color:#365841;padding:13px 16px;margin:7px 0;font-size:13px}
.result {background:linear-gradient(135deg,#FBFFF7,#F0F7EC)!important;border-color:#D6E6D3!important;padding:22px;margin:12px 0}
.status-good {background:#E6F2E3;border-left:4px solid #6F9C70;padding:15px;border-radius:7px 12px 12px 7px;color:#31583A}
.status-caution {background:#F5F0DB;border-left:4px solid #C4A75D;padding:15px;border-radius:7px 12px 12px 7px;color:#66552C}
.stAlert {border-radius:13px;border:1px solid var(--line)}
div[data-testid="stExpander"] {background:rgba(250,253,247,.88);border:1px solid var(--line);border-radius:15px}
div[data-testid="stExpander"] summary {color:var(--forest);font-weight:600}
hr {border-color:var(--line)!important}
[data-testid="stMetric"] {background:linear-gradient(145deg,#E8F2E4,#F3F8EF);padding:15px;border:1px solid var(--line);border-radius:14px}
[data-testid="stMetricValue"] {color:var(--forest)}
[data-testid="stFileUploader"] section {background:#FBFFF8;border:1px dashed #A9C6A7;border-radius:14px}
.footer {border-top:1px solid var(--line);padding-top:23px;margin-top:55px;text-align:center;color:#819184;font-size:11px;letter-spacing:1px;line-height:1.9}
@media(max-width:700px) {
 .block-container {padding-left:1rem!important;padding-right:1rem!important}
 .hero {padding:34px 25px;border-radius:23px}
 .hero h1 {font-size:clamp(42px,11vw,58px)}
 .hero:before {right:-30px;font-size:180px}
 .hero:after {right:8%;font-size:180px}
 .brandtag {font-size:8px;letter-spacing:1px}
}


/* VISUAL REDESIGN: living greenhouse, not a white dashboard */
.stApp {
 background:
   radial-gradient(ellipse at 0% 22%, rgba(171,211,171,.58), transparent 34%),
   radial-gradient(ellipse at 100% 48%, rgba(190,218,182,.58), transparent 34%),
   linear-gradient(135deg,#e3efdf 0%,#f3f7e9 42%,#e4efe2 100%) !important;
}
.block-container {max-width:1320px!important;padding-top:1.6rem!important}
.brandbar {border:0!important;margin-bottom:22px!important;padding:8px 8px 16px!important}
.brandname {font-size:43px!important;color:#153e2b!important;text-shadow:0 2px 0 rgba(255,255,255,.55)}
.brandtag {color:#52775b!important;background:rgba(255,255,255,.48);padding:9px 15px;border-radius:30px;border:1px solid rgba(76,123,82,.18)}
.hero {
 min-height:370px;padding:68px 66px 58px!important;border-radius:34px!important;
 background:
  linear-gradient(90deg,rgba(8,43,27,.92) 0%,rgba(16,62,39,.82) 48%,rgba(22,70,43,.28) 100%),
  url('https://images.unsplash.com/photo-1448375240586-882707db888b?auto=format&fit=crop&w=2000&q=88') center 48%/cover!important;
 box-shadow:0 26px 65px rgba(23,65,39,.25),inset 0 0 0 1px rgba(255,255,255,.22)!important;
}
.hero:before {content:'❧';right:4%;top:-95px;font-size:390px;color:rgba(227,249,213,.20)!important;filter:drop-shadow(0 8px 24px rgba(0,0,0,.12))}
.hero:after {content:'✿';right:27%;bottom:-155px;font-size:390px;color:rgba(231,245,213,.13)!important}
.hero h1 {font-size:clamp(52px,6.4vw,82px)!important;text-shadow:0 3px 22px rgba(0,0,0,.24)}
.hero h1 em {color:#D7F0C2!important}
.hero-kicker {display:inline-block;background:rgba(226,244,210,.13);border:1px solid rgba(234,248,222,.34);padding:9px 14px;border-radius:30px;letter-spacing:3px}
.hero p {font-size:16px!important;max-width:620px;text-shadow:0 2px 12px rgba(0,0,0,.25)}
.hero-note {background:rgba(226,244,210,.16)!important;border-color:rgba(234,248,222,.5)!important}
/* Three distinct botanical collection cards */
[data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child(1) .feature {background:linear-gradient(145deg,#d9ebd5,#b9d7b5)!important;border:1px solid #a8cba6!important}
[data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child(2) .feature {background:linear-gradient(145deg,#e7e8d0,#d2d9b2)!important;border:1px solid #c5d09f!important}
[data-testid="stHorizontalBlock"] [data-testid="column"]:nth-child(3) .feature {background:linear-gradient(145deg,#d8e9e6,#b9d9d0)!important;border:1px solid #a9cbc0!important}
.feature {min-height:154px!important;border-radius:25px!important;text-align:left!important;padding:28px 24px!important;box-shadow:0 12px 30px rgba(32,78,47,.10)!important;position:relative;overflow:hidden}
.feature:after {content:'❧';position:absolute;right:9px;bottom:-35px;font:110px Georgia,serif;color:rgba(34,83,48,.15);transform:rotate(-24deg)}
.feature-icon {font-size:34px!important;color:#285d3d!important}
.feature-title {font-family:'Playfair Display',serif!important;font-size:18px!important;color:#173e2b!important}
.feature-sub {font-size:12px!important;color:#45664c!important}
/* Replace identical white panels with soft glass-green surfaces */
div[data-testid="stVerticalBlockBorderWrapper"] {background:rgba(249,253,243,.78)!important;border:1px solid rgba(114,157,111,.30)!important;border-radius:23px!important;box-shadow:0 12px 34px rgba(38,83,47,.075)!important;backdrop-filter:blur(8px)}
.result {background:linear-gradient(135deg,#edf6e9,#e2efdf)!important;border:1px solid #c7ddc4!important}
.care {background:linear-gradient(100deg,#dcebd8,#eef4df)!important;border-left:4px solid #68966b!important}
.stButton>button,[data-testid="stFormSubmitButton"]>button {background:linear-gradient(115deg,#16452e,#34764b)!important;border-radius:30px!important;box-shadow:0 8px 20px rgba(23,75,44,.23)!important}
.stButton>button:hover,[data-testid="stFormSubmitButton"]>button:hover {background:linear-gradient(115deg,#b2cf9e,#6e9b69)!important;color:#173e2b!important;transform:translateY(-2px)}
.stTextInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"]>div,.stMultiSelect div[data-baseweb="select"]>div,.stNumberInput input {background:rgba(255,255,248,.88)!important;border:1px solid #c4d8c1!important;border-radius:14px!important}
.stTabs [aria-selected="true"] {color:#245d39!important;border-bottom:3px solid #78a96f!important}
.stTabs [data-baseweb="tab"] {font-weight:600}
div[data-testid="stExpander"] {background:rgba(242,249,236,.82)!important;border:1px solid #c9ddc4!important;border-radius:18px!important}
[data-testid="stMetric"] {background:linear-gradient(145deg,#dcebd8,#edf3dc)!important;border:1px solid #c6d9bb!important;border-radius:18px!important}
[data-testid="stFileUploader"] section {background:rgba(245,250,239,.9)!important;border:1px dashed #8eb38a!important;border-radius:18px!important}
.stAlert {background:rgba(246,250,239,.92)!important;border:1px solid #c9ddc4!important}
.eyebrow {color:#477c50!important;letter-spacing:3px!important}
.section-heading {color:#19462f!important}
.footer {color:#5e8063!important;border-color:#b8d0b3!important}
@media(max-width:700px){.hero{padding:38px 25px!important;min-height:330px}.hero h1{font-size:46px!important}.brandname{font-size:34px!important}}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def section_heading(number, eyebrow, heading, description):

    st.markdown(
        f'<div class="eyebrow">{number} — '
        f'{html.escape(eyebrow)}</div>'
        f'<div class="section-heading">'
        f'{html.escape(heading)}</div>'
        f'<div class="section-description">'
        f'{html.escape(description)}</div>',
        unsafe_allow_html=True
    )


def show_care(recommendations):

    for recommendation in recommendations or []:

        st.markdown(
            f'<div class="care">✿ '
            f'{html.escape(str(recommendation))}</div>',
            unsafe_allow_html=True
        )


def display_diagnosis(result):

    st.markdown(
        '<div class="result">',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="eyebrow">LEADING RULE-BASED FINDING</div>',
        unsafe_allow_html=True
    )

    st.subheader(
        result.get("name", "Possible plant health issue")
    )

    st.markdown(
        '<div class="status-caution">'
        'This is a preliminary finding, not a confirmed diagnosis. '
        'It is based on the symptoms and growing-condition '
        'information provided.'
        '</div>',
        unsafe_allow_html=True
    )

    explanation = result.get("explanation")

    if explanation:

        st.markdown("**Why BotaniQ flagged this**")
        st.write(explanation)

    matched = result.get("matched_symptoms", [])

    if matched:

        st.markdown("**Evidence observed**")

        labels = [
            COMBINED_SYMPTOMS.get(
                item,
                item.replace("_", " ").title()
            )
            for item in matched
        ]

        st.write(" · ".join(labels))

    st.markdown("**Suggested next steps**")

    show_care(result.get("care", []))

    st.markdown("</div>", unsafe_allow_html=True)



# ==========================================================
# HEADER — BOTANIQ BRANDING AND HERO
# ==========================================================

st.html("""
<div class="brandbar">
    <div class="brandname">BotaniQ<span>.</span></div>
    <div class="brandtag">NATURE MEETS INTELLIGENCE</div>
</div>

<div class="hero">
    <div class="hero-kicker">
        ✦ YOUR PERSONAL PLANT COMPANION
    </div>

    <h1>
        Every leaf has a story.<br>
        <em>Let's understand it.</em>
    </h1>

    <p>
        Explore possible plant-health concerns through
        symptom observations, growing conditions and
        optional image analysis.
    </p>

    <div class="hero-note">
        🌿 PLANT HEALTH · EXPERT REASONING · THOUGHTFUL CARE
    </div>
</div>
""")

# ==========================================================
# FEATURE CARDS
# ==========================================================

cols = st.columns(3)

features = [
    ("⌕", "Evidence-led diagnosis", "Symptoms and conditions"),
    ("✧", "Environmental analysis", "Growing-condition insights"),
    ("❀", "Plant image analysis", "Visual colour observations")
]

for col, feature in zip(cols, features):
    with col:
        st.markdown(
            f"""
            <div class="feature">
                <div class="feature-icon">{feature[0]}</div>
                <div class="feature-title">{feature[1]}</div>
                <div class="feature-sub">{feature[2]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

st.write("")



# ==========================================================
# 01 — PLANT SELECTION
# ==========================================================

section_heading(
    "01",
    "THE BEGINNING",
    "Meet your plant",
    "Search by common plant name. Start typing to filter the list."
)

with st.container(border=True):

    plant_names = sorted(
        PLANTS.keys(),
        key=str.casefold
    )

    plant = st.selectbox(
        "Choose or search for your plant",
        options=plant_names,
        index=(
            plant_names.index("Tomato")
            if "Tomato" in plant_names else 0
        ),
        placeholder="Type a plant name...",
        help="Start typing the first few letters to find a plant."
    )

    plant_info = PLANTS.get(plant, {})

    st.caption(
        plant_info.get("description", "")
    )

    botanical = plant_info.get("botanical_name")

    if botanical:
        st.caption(f"Botanical name: {botanical}")


st.write("")


# ==========================================================
# 02 — ADVANCED SYMPTOM SELECTION
# ==========================================================

section_heading(
    "02",
    "WHAT DO YOU NOTICE?",
    "Tell us what you see",
    "Explore the symptom categories and select every symptom "
    "you can actually observe."
)

selected_symptoms = []

with st.container(border=True):

    st.markdown("### 🌿 Symptom explorer")

    st.caption(
        "You can select symptoms from multiple categories. "
        "Use the search box to find a particular observation."
    )

    # Search all symptoms
    search_query = st.text_input(
        "⌕ Search symptoms",
        placeholder="For example: yellow, insects, spots, roots..."
    )

    if search_query.strip():

        query = search_query.strip().casefold()

        matching_symptoms = []

        for key, details in ALL_SYMPTOMS.items():

            searchable_text = (
                key + " " +
                details["label"] + " " +
                details["description"] + " " +
                details["group"]
            ).casefold()

            if query in searchable_text:

                matching_symptoms.append(
                    (key, details)
                )

        if matching_symptoms:

            st.markdown("**Matching symptoms**")

            for key, details in matching_symptoms:

                selected = st.checkbox(
                    details["label"],
                    key=f"search_symptom_{key}",
                    help=details["description"]
                )

                if selected:
                    selected_symptoms.append(key)

        else:

            st.info(
                "No matching symptoms found. "
                "Try another search term."
            )

    else:

        # Category-based symptom selection
        for group, symptoms in SYMPTOM_CATALOG.items():

            with st.expander(
                f"🌱 {group} ({len(symptoms)} symptoms)",
                expanded=False
            ):

                for key, details in symptoms.items():

                    selected = st.checkbox(
                        details["label"],
                        key=f"category_symptom_{key}",
                        help=details["description"]
                    )

                    if selected:
                        selected_symptoms.append(key)

        # Keep old symptoms available if they are not already
        # represented by the expanded symptom catalogue.
        extra_symptoms = {
            key: value
            for key, value in SYMPTOMS.items()
            if key not in ALL_SYMPTOMS
        }

        if extra_symptoms:

            with st.expander(
                "🌿 Additional existing symptoms",
                expanded=False
            ):

                for key, label in extra_symptoms.items():

                    selected = st.checkbox(
                        label,
                        key=f"legacy_symptom_{key}"
                    )

                    if selected:
                        selected_symptoms.append(key)

    selected_symptoms = list(dict.fromkeys(selected_symptoms))

    st.divider()

    st.markdown(
        f"**Selected symptoms: {len(selected_symptoms)}**"
    )

    if selected_symptoms:

        selected_labels = [
            COMBINED_SYMPTOMS.get(
                key,
                key.replace("_", " ").title()
            )
            for key in selected_symptoms
        ]

        st.write(" · ".join(selected_labels))

    else:

        st.caption("No symptoms selected yet.")


st.write("")


# ==========================================================
# 03 — ENVIRONMENTAL ANALYSIS
# ==========================================================

section_heading(
    "03",
    "YOUR PLANT'S ENVIRONMENT",
    "Understand its surroundings",
    "Growing conditions help distinguish problems "
    "that can produce similar symptoms."
)

with st.container(border=True):

    env_col1, env_col2 = st.columns(2)

    with env_col1:

        sunlight = st.selectbox(
            "☀️ Sunlight exposure",
            ["Low", "Indirect", "Direct"]
        )

        watering = st.selectbox(
            "💧 Watering frequency",
            [
                "Not sure",
                "Daily",
                "Every 2-3 days",
                "Weekly",
                "Occasionally"
            ]
        )

    with env_col2:

        soil_moisture = st.selectbox(
            "🌱 Soil moisture",
            ["Not sure", "Dry", "Moist", "Wet"]
        )

        temperature = st.slider(
            "🌡️ Approximate temperature (°C)",
            0, 50, 25
        )


st.caption(
    "Tip: Check soil moisture a little below the surface, "
    "rather than judging only by its appearance."
)

st.write("")


# ==========================================================
# 04 — IMAGE UPLOAD
# ==========================================================

section_heading(
    "04",
    "SEE YOUR PLANT",
    "A picture tells a story",
    "Upload a clear photograph of the affected leaves "
    "or the whole plant."
)

with st.container(border=True):

    uploaded_image = st.file_uploader(
        "Upload plant photograph",
        type=["jpg", "jpeg", "png"],
        help=(
            "Use a well-lit, in-focus photograph. "
            "Include both affected and healthy leaves if possible."
        )
    )

    if uploaded_image is not None:

        st.image(
            uploaded_image,
            caption="Uploaded plant photograph",
            use_container_width=True
        )


st.write("")


# ==========================================================
# 05 — RUN ANALYSIS
# ==========================================================

section_heading(
    "05",
    "THE INTELLIGENCE",
    "Let's understand your plant",
    "BotaniQ will compare your observations with "
    "the available diagnostic rules."
)


if st.button(
    "✦ Analyse plant health",
    use_container_width=True
):

    if not selected_symptoms and soil_moisture == "Not sure":

        st.warning(
            "Select at least one visible symptom or "
            "provide a soil-moisture observation."
        )

    elif (
        "wet_soil" in selected_symptoms
        and "dry_soil" in selected_symptoms
    ):

        st.warning(
            "You selected both wet soil and dry soil. "
            "Please correct this conflicting observation."
        )

    else:

        try:

            with st.spinner(
                "BotaniQ is examining the available evidence..."
            ):

                moisture_input = (
                    None
                    if soil_moisture == "Not sure"
                    else soil_moisture
                )

                watering_input = (
                    None
                    if watering == "Not sure"
                    else watering
                )

                symptom_results = diagnose_plant(
                    plant,
                    selected_symptoms,
                    soil_moisture=moisture_input,
                    watering=watering_input,
                    sunlight=sunlight,
                    temperature=temperature
                )

                environment_results = analyze_environment(
                    plant,
                    sunlight,
                    watering if watering != "Not sure"
                    else "Occasionally",
                    soil_moisture if soil_moisture != "Not sure"
                    else "Moist",
                    temperature
                )

                image_results = None

                if uploaded_image is not None:

                    uploaded_image.seek(0)

                    image_results = analyze_image(
                        uploaded_image
                    )

            st.markdown("---")

            section_heading(
                "01",
                "SYMPTOM INTELLIGENCE",
                "Diagnostic assessment",
                "The strongest supported finding, or an explanation "
                "of why the evidence is not yet sufficient."
            )

            if symptom_results:

                display_diagnosis(
                    symptom_results[0]
                )

            else:

                st.markdown(
                    '<div class="status-caution">'
                    '<strong>No clear diagnosis yet.</strong><br>'
                    'The available observations do not uniquely '
                    'support one of the current diagnostic rules. '
                    'BotaniQ will not guess or show misleading percentages.'
                    '</div>',
                    unsafe_allow_html=True
                )

                st.markdown("**Useful next observations**")

                st.write(
                    "- Check soil moisture below the surface.\n"
                    "- Look at the newest and oldest leaves separately.\n"
                    "- Check whether spots have defined edges or rings.\n"
                    "- Look for powdery coatings or insect activity.\n"
                    "- Check the underside of leaves for pests or webbing.\n"
                    "- Note whether symptoms are spreading."
                )

                st.info(
                    "New symptoms are now available for selection. "
                    "However, not every symptom has a corresponding "
                    "diagnostic rule yet. We will expand those rules "
                    "in the next development phase."
                )

            # --------------------------------------------------
            # TREATMENT & RECOVERY RECOMMENDATIONS
            # --------------------------------------------------

            st.markdown("---")

            section_heading(
                "02",
                "TREATMENT INTELLIGENCE",
                "Treatment & recovery plan",
                "Plant-specific care guidance linked to the selected symptoms "
                "and the leading diagnostic finding, when available."
            )

            leading_diagnosis = (
                symptom_results[0] if symptom_results else None
            )

            render_treatment_recommendations(
                plant_name=plant,
                symptoms=selected_symptoms,
                diagnosis=leading_diagnosis,
                st=st
            )

            # --------------------------------------------------
            # ENVIRONMENTAL RESULTS
            # --------------------------------------------------

            st.markdown("---")

            section_heading(
                "03",
                "ENVIRONMENTAL INTELLIGENCE",
                "Environmental findings",
                "General growing-condition observations."
            )

            with st.container(border=True):

                findings = environment_results.get(
                    "findings", []
                )

                recommendations = environment_results.get(
                    "recommendations", []
                )

                if findings:

                    for finding in findings:
                        st.markdown(f"- {finding}")

                else:

                    st.write(
                        "No specific environmental findings were returned."
                    )

                if recommendations:

                    st.markdown("**Care suggestions**")

                    show_care(recommendations)

            # --------------------------------------------------
            # IMAGE RESULTS
            # --------------------------------------------------

            st.markdown("---")

            section_heading(
                "04",
                "VISUAL INTELLIGENCE",
                "Plant image analysis",
                "Colour analysis describes visible patterns, "
                "but cannot confirm a disease."
            )

            if image_results is not None:

                with st.container(border=True):

                    metric1, metric2, metric3 = st.columns(3)

                    metric1.metric(
                        "Green",
                        f"{image_results.get('green_percentage', 0)}%"
                    )

                    metric2.metric(
                        "Yellow",
                        f"{image_results.get('yellow_percentage', 0)}%"
                    )

                    metric3.metric(
                        "Brown",
                        f"{image_results.get('brown_percentage', 0)}%"
                    )

                    st.markdown("**Visual observations**")

                    for finding in image_results.get("findings", []):
                        st.write(f"• {finding}")

                    st.markdown("**Suggested actions**")

                    show_care(
                        image_results.get("recommendations", [])
                    )

            else:

                st.info(
                    "No photograph was uploaded, "
                    "so image analysis was skipped."
                )

            # --------------------------------------------------
            # FINAL REPORT
            # --------------------------------------------------

            st.markdown("---")

            st.html("""
            <div class="hero">
                <div class="hero-kicker">✦ BOTANIQ HEALTH REPORT</div>
                <h1>Care begins<br><em>with observation.</em></h1>
                <p>Use these findings as a starting point. Recheck your plant after making a measured care change, and seek local horticultural advice if symptoms worsen or spread.</p>
                <div class="hero-note">🌱 THANK YOU FOR GROWING WITH BOTANIQ</div>
            </div>
            """)

            st.info(
                "BotaniQ provides preliminary, rule-based guidance. "
                "A rule match is not a laboratory-confirmed diagnosis "
                "or a calibrated probability. Image colour percentages "
                "describe pixels, not disease likelihood."
            )

        except Exception as error:

            st.error(
                "Something went wrong during analysis."
            )

            st.exception(error)


# ==========================================================
# 06 — PLANT CARE INTELLIGENCE
# ==========================================================

section_heading(
    "06",
    "GROW WITH CONFIDENCE",
    "Plant Care Intelligence",
    "Explore practical, plant-specific care guidance for watering, "
    "light, soil, feeding, maintenance and India's seasons."
)

with st.expander("🌿 Open the complete Plant Care Guide", expanded=False):
    render_plant_care(plant_names=PLANTS.keys())


# ==========================================================
# ABOUT BOTANIQ
# ==========================================================

with st.expander(
    "🌿 Discover the intelligence behind BotaniQ"
):

    st.write("""
    BotaniQ is an educational AI plant-care project combining:

    1. An extensive searchable plant knowledge base.
    2. Categorised symptom intelligence.
    3. Rule-based diagnostic reasoning.
    4. Plant-specific disease knowledge.
    5. Environmental condition analysis.
    6. Basic computer-vision colour analysis.

    The diagnostic engine evaluates conditions only when
    appropriate diagnostic rules are available.

    A plant appearing in the catalogue does not mean
    every disease or pest has been covered.
    """)


st.markdown("""
<div class="footer">
    BOTANIQ · GROW WITH KNOWLEDGE<br><br>
    Made with care for every little green thing. 🌿
</div>
""", unsafe_allow_html=True)
