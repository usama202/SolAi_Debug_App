import inspect

import streamlit as st


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="SolarAI | Solar Planning",
    page_icon="☀️",
    layout="wide",
    initial_sidebar_state="expanded",
)

ss = st.session_state

# `use_container_width` was replaced by `width="stretch"` in newer Streamlit
# versions. Detect which one is available so the app runs on both.
BTN_FULL = (
    {"width": "stretch"}
    if "width" in inspect.signature(st.button).parameters
    else {"use_container_width": True}
)
IMG_FULL = (
    {"width": "stretch"}
    if "width" in inspect.signature(st.image).parameters
    else {"use_container_width": True}
)


# =========================================================
# DESIGN SYSTEM
# =========================================================

st.markdown(
    """
<style>

@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --forest: #123B32;
    --forest-light: #245344;
    --emerald: #15966A;
    --emerald-dark: #117C57;
    --amber: #F2B544;
    --amber-dark: #E0A02B;
    --bg: #F5F8F6;
    --surface: #FFFFFF;
    --soft: #EAF3EE;
    --line: #DFE9E3;
    --ink: #263B35;
    --muted: #5B6C64;
}

/* ---------- Base ---------- */

.stApp {
    background-color: var(--bg);
    color: var(--ink);
}

.stApp, .stApp h1, .stApp h2, .stApp h3, .stApp h4,
.stApp p, .stApp li, .stApp label, .stApp button,
.stApp input, .stApp textarea {
    font-family: "Plus Jakarta Sans", "Segoe UI", sans-serif;
}

.block-container {
    max-width: 1280px;
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}

/* Hide default Streamlit chrome that makes the app look like a prototype */
#MainMenu, footer, .stDeployButton {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background-color: transparent;
}

/* ---------- Typography ---------- */

h1 {
    color: var(--forest) !important;
    font-size: 2.2rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.6px;
    line-height: 1.2 !important;
}

h2 {
    color: var(--forest) !important;
    font-size: 1.5rem !important;
    font-weight: 700 !important;
}

h3 {
    color: var(--forest) !important;
    font-size: 1.1rem !important;
    font-weight: 700 !important;
}

.stApp .stMarkdown p,
.stApp label {
    color: var(--muted);
}

.stApp [data-testid="stCaptionContainer"] {
    color: var(--muted);
}

.page-description {
    color: var(--muted);
    font-size: 1.02rem;
    line-height: 1.7;
    max-width: 46rem;
    margin-top: -6px;
}

/* ---------- Containers ---------- */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--surface);
    border: 1px solid var(--line);
    border-radius: 12px;
}

/* ---------- Workflow stepper ---------- */

.stepper {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin: 18px 0 22px 0;
}

.step {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 8px 16px 8px 8px;
    border: 1px solid var(--line);
    border-radius: 999px;
    background: var(--surface);
    color: var(--muted);
    font-size: 0.88rem;
    font-weight: 600;
}

.step-marker {
    width: 26px;
    height: 26px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 0.78rem;
    font-weight: 700;
    background: var(--soft);
    color: var(--forest);
}

.step-done .step-marker {
    background: var(--emerald);
    color: #FFFFFF;
}

.step-active {
    border-color: var(--forest);
    color: var(--forest);
    box-shadow: 0 0 0 3px rgba(21, 150, 106, 0.14);
}

.step-active .step-marker {
    background: var(--forest);
    color: #FFFFFF;
}

/* ---------- Status badges and placeholders ---------- */

.badge {
    display: inline-block;
    padding: 3px 11px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
    background: var(--soft);
    color: var(--forest);
}

.badge-pending {
    background: #FDF1D6;
    color: #7A5410;
}

.placeholder {
    border: 1px dashed #AFC8B9;
    border-radius: 10px;
    background: #F8FAF8;
    padding: 2.6rem 1rem;
    text-align: center;
}

.placeholder-title {
    color: var(--forest);
    font-weight: 700;
    margin-bottom: 4px;
}

.placeholder-text {
    color: var(--muted);
    font-size: 0.92rem;
}

.step-number {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 30px;
    height: 30px;
    border-radius: 50%;
    background: var(--forest);
    color: #FFFFFF;
    font-size: 0.85rem;
    font-weight: 700;
    margin-bottom: 10px;
}

.tip-list {
    margin: 0;
    padding-left: 1.1rem;
    color: var(--muted);
    line-height: 1.9;
    font-size: 0.94rem;
}

/* ---------- Home hero ---------- */

.st-key-hero {
    background-color: var(--forest);
    border-radius: 16px;
    padding: 2.2rem 2.4rem;
}

.st-key-hero .hero-title {
    color: #FFFFFF;
    font-size: 2.5rem;
    font-weight: 800;
    line-height: 1.15;
    letter-spacing: -0.8px;
    margin-bottom: 0.9rem;
}

.st-key-hero .hero-text {
    color: #C9DDD3;
    font-size: 1.05rem;
    line-height: 1.7;
    max-width: 34rem;
    margin-bottom: 1.4rem;
}

.st-key-hero .ready-title {
    color: #FFFFFF;
    font-weight: 700;
    margin-bottom: 0.4rem;
}

.st-key-hero ul {
    color: #C9DDD3;
    padding-left: 1.1rem;
    line-height: 1.9;
    margin: 0;
}

.st-key-hero .stButton > button {
    background-color: var(--amber);
    border-color: var(--amber);
}

.st-key-hero .stButton > button:hover {
    background-color: var(--amber-dark);
    border-color: var(--amber-dark);
}

.st-key-hero .stButton > button p {
    color: var(--forest) !important;
    font-weight: 700;
}

/* ---------- Sidebar ---------- */

section[data-testid="stSidebar"] {
    background-color: var(--forest);
    border-right: 1px solid #214D41;
}

section[data-testid="stSidebar"] * {
    color: #F5F8F6 !important;
}

section[data-testid="stSidebar"] .brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 6px;
}

section[data-testid="stSidebar"] .brand-mark {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: var(--amber);
    color: var(--forest) !important;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.3rem;
}

section[data-testid="stSidebar"] .brand-name {
    font-size: 1.25rem;
    font-weight: 800;
    line-height: 1.1;
}

section[data-testid="stSidebar"] .brand-tag {
    font-size: 0.78rem;
    opacity: 0.7;
}

section[data-testid="stSidebar"] .side-heading {
    font-size: 0.8rem;
    font-weight: 700;
    opacity: 0.65;
    margin: 4px 0 8px 0;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] {
    width: 100%;
    padding: 10px 14px;
    margin: 0 0 2px 0;
    border-radius: 8px;
    font-size: 0.95rem;
}

/* Hide the radio dot so the radio group reads as navigation */
section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] > div:first-child {
    display: none;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"]:hover {
    background-color: var(--forest-light);
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {
    background-color: var(--forest-light);
    font-weight: 700;
}

section[data-testid="stSidebar"] .side-status {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 6px 2px;
    font-size: 0.88rem;
}

section[data-testid="stSidebar"] .side-status-value {
    margin-left: auto;
    font-size: 0.8rem;
    opacity: 0.65;
}

section[data-testid="stSidebar"] .dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: #4B7466;
}

section[data-testid="stSidebar"] .dot-on {
    background: #4FD6A2;
}

section[data-testid="stSidebar"] .stButton > button {
    background: transparent;
    border: 1px solid #3D6A5B;
}

section[data-testid="stSidebar"] .stButton > button:hover {
    background: var(--forest-light);
}

/* ---------- Metrics ---------- */

[data-testid="stMetric"] {
    background-color: #F1F7F3;
    border: 1px solid var(--line);
    border-radius: 10px;
    padding: 16px 18px;
}

[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
    font-size: 0.85rem;
}

[data-testid="stMetricValue"] {
    color: var(--forest) !important;
    font-weight: 800;
    font-size: 1.6rem;
}

/* ---------- Buttons ---------- */

.stButton > button {
    border-radius: 8px;
    min-height: 44px;
    font-weight: 600;
    border: 1px solid #D5E2DA;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}

.stButton > button[kind="primary"] {
    background-color: var(--emerald);
    border-color: var(--emerald);
    color: #FFFFFF;
}

.stButton > button[kind="primary"]:hover {
    background-color: var(--emerald-dark);
    border-color: var(--emerald-dark);
}

.stButton > button:focus-visible {
    outline: 3px solid rgba(21, 150, 106, 0.35);
    outline-offset: 2px;
}

/* ---------- Form inputs ---------- */

div[data-baseweb="input"],
div[data-baseweb="base-input"],
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border-radius: 8px;
}

div[data-baseweb="input"],
div[data-baseweb="select"] > div {
    border: 1px solid #D5E2DA;
    min-height: 44px;
}

[data-testid="stFileUploader"] section {
    background-color: #F8FAF8;
    border: 1px dashed #AFC8B9;
    border-radius: 10px;
}

[data-testid="stAlert"] {
    border-radius: 10px;
}

hr {
    border-color: var(--line);
}

.stProgress > div > div > div {
    background-color: var(--emerald);
}

</style>
""",
    unsafe_allow_html=True,
)


# =========================================================
# SESSION STATE
# =========================================================

ss.setdefault("page", "Home")
ss.setdefault("site_info", {})
ss.setdefault("roof_images", [])
ss.setdefault("cost_requirements", {})


# =========================================================
# CONSTANTS
# =========================================================

PAGES = [
    "Home",
    "Site Assessment",
    "Roof Analysis",
    "Solar Prediction",
    "Cost Estimation",
]

WORKFLOW = [
    ("Site assessment", "Add your location, property type and monthly electricity use."),
    ("Roof analysis", "Upload photos of your roof so the available space can be reviewed."),
    ("Solar prediction", "See expected monthly generation, savings and payback time."),
    ("Cost estimation", "Choose your equipment and installation type to prepare a budget."),
]

PROPERTY_TO_INSTALLATION = {
    "House": "Residential",
    "Commercial": "Commercial",
    "Industrial": "Industrial",
}


# =========================================================
# HELPERS
# =========================================================

def navigate(target):
    """Used as an on_click callback so it can safely change the sidebar radio."""
    ss["page"] = target


def reset_data():
    ss["site_info"] = {}
    ss["roof_images"] = []
    ss["cost_requirements"] = {}


def workflow_progress():
    return {
        1: bool(ss["site_info"]),
        2: bool(ss["roof_images"]),
        3: False,  # becomes True once the prediction model is connected
        4: bool(ss["cost_requirements"]),
    }


def stepper(current):
    done = workflow_progress()
    items = []

    for number, (label, _) in enumerate(WORKFLOW, start=1):
        classes = ["step"]
        if number == current:
            classes.append("step-active")
        if done[number]:
            classes.append("step-done")

        marker = "✓" if done[number] else str(number)

        items.append(
            f'<div class="{" ".join(classes)}">'
            f'<span class="step-marker">{marker}</span>{label}</div>'
        )

    st.markdown(
        f'<div class="stepper">{"".join(items)}</div>',
        unsafe_allow_html=True,
    )


def page_header(title, description, step):
    st.title(title)

    st.markdown(
        f'<p class="page-description">{description}</p>',
        unsafe_allow_html=True,
    )

    stepper(step)


def section_heading(title, description=None):
    st.subheader(title)

    if description:
        st.caption(description)


def badge(text, kind=""):
    css = "badge badge-pending" if kind == "pending" else "badge"
    return f'<span class="{css}">{text}</span>'


def placeholder(title, text):
    st.markdown(
        f'<div class="placeholder">'
        f'<div class="placeholder-title">{title}</div>'
        f'<div class="placeholder-text">{text}</div>'
        f"</div>",
        unsafe_allow_html=True,
    )


def property_overview(site_info):
    with st.container(border=True):
        if site_info:
            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Location", site_info.get("city", "Not provided"))
            col2.metric("Property type", site_info.get("property_type", "Not provided"))
            col3.metric(
                "Monthly usage",
                f'{site_info.get("monthly_units", 0):,} units',
            )
            col4.metric(
                "Monthly bill",
                f'Rs. {site_info.get("monthly_bill", 0):,}',
            )
        else:
            st.info(
                "No property details yet. Complete the Site Assessment "
                "to see them here."
            )
            st.button(
                "Go to Site Assessment",
                on_click=navigate,
                args=("Site Assessment",),
                key="overview_go_site",
            )


def nav_row(back=None, forward=None, forward_disabled=False):
    st.write("")
    st.divider()

    col_back, _, col_next = st.columns([1, 1.4, 1])

    with col_back:
        if back:
            st.button(
                f"Back to {back}",
                on_click=navigate,
                args=(back,),
                key=f"back_{back}",
                **BTN_FULL,
            )

    with col_next:
        if forward:
            st.button(
                f"Continue to {forward}",
                on_click=navigate,
                args=(forward,),
                key=f"next_{forward}",
                disabled=forward_disabled,
                **BTN_FULL,
            )


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown(
    '<div class="brand">'
    '<div class="brand-mark">☀</div>'
    "<div>"
    '<div class="brand-name">SolarAI</div>'
    '<div class="brand-tag">Solar planning workspace</div>'
    "</div></div>",
    unsafe_allow_html=True,
)

st.sidebar.write("")

page = st.sidebar.radio(
    "Navigation",
    PAGES,
    key="page",
    label_visibility="collapsed",
)

st.sidebar.write("")
st.sidebar.markdown('<div class="side-heading">Your progress</div>', unsafe_allow_html=True)

_done = workflow_progress()
_roof_count = len(ss["roof_images"])

_status_rows = [
    ("Site assessment", _done[1], "Saved" if _done[1] else "Not started"),
    ("Roof images", _done[2], f"{_roof_count} saved" if _roof_count else "Not started"),
    ("Solar prediction", False, "Awaiting model"),
    ("Cost estimate", _done[4], "Saved" if _done[4] else "Not started"),
]

st.sidebar.markdown(
    "".join(
        f'<div class="side-status">'
        f'<span class="dot {"dot-on" if on else ""}"></span>{label}'
        f'<span class="side-status-value">{value}</span></div>'
        for label, on, value in _status_rows
    ),
    unsafe_allow_html=True,
)

st.sidebar.write("")
st.sidebar.button(
    "Clear saved data",
    on_click=reset_data,
    key="reset_data",
    **BTN_FULL,
)


# =========================================================
# HOME PAGE
# =========================================================

if page == "Home":

    with st.container(key="hero"):
        col1, col2 = st.columns([1.5, 1], gap="large")

        with col1:
            st.markdown(
                '<div class="hero-title">Plan your solar installation with confidence.</div>'
                '<div class="hero-text">Work through four short steps covering your '
                "property, your roof, expected output and costs. Everything stays "
                "in one place, so you can decide what to install.</div>",
                unsafe_allow_html=True,
            )

            st.button(
                "Start site assessment",
                type="primary",
                on_click=navigate,
                args=("Site Assessment",),
                key="hero_start",
            )

        with col2:
            st.markdown(
                '<div class="ready-title">Have these ready</div>'
                "<ul>"
                "<li>A recent electricity bill</li>"
                "<li>Photos of your roof from a few angles</li>"
                "<li>The system size you have in mind (optional)</li>"
                "</ul>",
                unsafe_allow_html=True,
            )

    st.write("")

    section_heading(
        "How it works",
        "Four steps, in order. You can return to any of them later.",
    )

    columns = st.columns(4)

    for number, (column, (label, text)) in enumerate(zip(columns, WORKFLOW), start=1):
        with column:
            with st.container(border=True):
                st.markdown(
                    f'<div class="step-number">{number}</div>',
                    unsafe_allow_html=True,
                )
                st.subheader(label)
                st.write(text)

    st.write("")

    section_heading("Why use SolarAI")

    col1, col2, col3 = st.columns(3, gap="large")

    with col1:
        st.markdown("**One place for your details**")
        st.write(
            "Keep property information and electricity usage together "
            "instead of spread across notes and messages."
        )

    with col2:
        st.markdown("**A clear view of your roof**")
        st.write(
            "Roof photos are collected up front so installers and "
            "analysis tools work from the same material."
        )

    with col3:
        st.markdown("**Budget before you commit**")
        st.write(
            "Define the equipment you want and prepare a cost "
            "estimate before speaking to installers."
        )


# =========================================================
# SITE ASSESSMENT
# =========================================================

elif page == "Site Assessment":

    page_header(
        "Site Assessment",
        "Tell us where the system will be installed and how much electricity you use.",
        step=1,
    )

    saved_info = ss["site_info"]

    section_heading("Property", "The location the solar system will serve.")

    with st.container(border=True):
        col1, col2 = st.columns(2)

        with col1:
            city = st.text_input(
                "City",
                value=saved_info.get("city", ""),
                placeholder="For example, Islamabad",
            )

            property_options = ["House", "Commercial", "Industrial"]
            saved_property = saved_info.get("property_type", "House")

            property_type = st.selectbox(
                "Property type",
                property_options,
                index=property_options.index(saved_property),
            )

        with col2:
            address = st.text_input(
                "Property address",
                value=saved_info.get("address", ""),
                placeholder="Street, area or sector",
            )

    st.write("")

    section_heading(
        "Electricity use",
        "Use an average month. Your bill shows both figures.",
    )

    with st.container(border=True):
        col1, col2 = st.columns(2)

        with col1:
            monthly_bill = st.number_input(
                "Monthly electricity bill (Rs.)",
                min_value=0,
                value=int(saved_info.get("monthly_bill", 0)),
                step=500,
            )

        with col2:
            monthly_units = st.number_input(
                "Monthly consumption (units)",
                min_value=0,
                value=int(saved_info.get("monthly_units", 0)),
                step=50,
            )

        if monthly_bill > 0 and monthly_units > 0:
            st.caption(
                f"Your average rate is Rs. {monthly_bill / monthly_units:,.1f} per unit."
            )

    st.write("")

    section_heading(
        "Electricity bill",
        "Optional. Attach a recent bill for reference (PDF, JPG or PNG).",
    )

    with st.container(border=True):
        bill_file = st.file_uploader(
            "Upload electricity bill",
            type=["pdf", "jpg", "jpeg", "png"],
            label_visibility="collapsed",
        )

        if bill_file:
            st.success(f"Selected: {bill_file.name}")
        elif saved_info.get("bill_filename"):
            st.caption(f'Previously saved: {saved_info["bill_filename"]}')

    st.write("")

    if st.button("Save site assessment", type="primary", **BTN_FULL):
        problems = []

        if not city.strip():
            problems.append("city")
        if not address.strip():
            problems.append("property address")
        if monthly_bill <= 0:
            problems.append("monthly bill")
        if monthly_units <= 0:
            problems.append("monthly consumption")

        if problems:
            st.error("Please complete: " + ", ".join(problems) + ".")
        else:
            ss["site_info"] = {
                "city": city.strip(),
                "property_type": property_type,
                "address": address.strip(),
                "monthly_bill": monthly_bill,
                "monthly_units": monthly_units,
                "bill_filename": (
                    bill_file.name
                    if bill_file
                    else saved_info.get("bill_filename", "")
                ),
            }

            st.success("Site assessment saved. You can continue to roof analysis.")

    nav_row(
        back="Home",
        forward="Roof Analysis",
        forward_disabled=not ss["site_info"],
    )


# =========================================================
# ROOF ANALYSIS
# =========================================================

elif page == "Roof Analysis":

    page_header(
        "Roof Analysis",
        "Upload photos of your roof so the available space can be reviewed.",
        step=2,
    )

    section_heading(
        "Property",
        "Details from your site assessment.",
    )

    property_overview(ss["site_info"])

    st.write("")

    section_heading(
        "Roof photos",
        "Add clear photos from several angles. JPG and PNG are supported.",
    )

    col_main, col_tips = st.columns([1.7, 1], gap="large")

    with col_main:
        with st.container(border=True):
            uploaded_images = st.file_uploader(
                "Select roof photos",
                type=["jpg", "jpeg", "png"],
                accept_multiple_files=True,
                key="roof_uploader",
                label_visibility="collapsed",
            )

            saved_images = ss["roof_images"]

            if uploaded_images:
                gallery = [
                    {"name": f.name, "data": f.getvalue()} for f in uploaded_images
                ]
                is_saved = [g["name"] for g in gallery] == [
                    s["name"] for s in saved_images
                ]
                status = (
                    f"{len(gallery)} photo(s) saved."
                    if is_saved
                    else f"{len(gallery)} photo(s) selected. Not saved yet."
                )
            else:
                gallery = saved_images
                status = f"{len(gallery)} photo(s) saved." if gallery else ""

            if status:
                st.caption(status)

            if gallery:
                preview_columns = st.columns(3)

                for index, image in enumerate(gallery):
                    with preview_columns[index % 3]:
                        st.image(image["data"], caption=image["name"], **IMG_FULL)

    with col_tips:
        with st.container(border=True):
            st.subheader("Photo tips")
            st.markdown(
                '<ul class="tip-list">'
                "<li>Capture the whole roof surface in each frame</li>"
                "<li>Include any water tanks, vents or satellite dishes</li>"
                "<li>Note nearby trees or taller buildings</li>"
                "<li>Take photos in daylight, away from harsh glare</li>"
                "</ul>",
                unsafe_allow_html=True,
            )

    st.write("")

    section_heading(
        "What the analysis will cover",
        "These checks are planned for the roof analysis module.",
    )

    with st.container(border=True):
        col1, col2 = st.columns(2)

        planned_checks = [
            "Available installation space",
            "Obstacles on the roof",
            "Shading conditions",
            "Suggested panel placement",
        ]

        for index, check in enumerate(planned_checks):
            with (col1 if index % 2 == 0 else col2):
                st.markdown(
                    f"{check} &nbsp; {badge('Coming soon', 'pending')}",
                    unsafe_allow_html=True,
                )

    st.write("")

    action_col, clear_col = st.columns([3, 1])

    with action_col:
        if st.button("Save roof photos", type="primary", **BTN_FULL):
            if not uploaded_images and not ss["roof_images"]:
                st.error("Upload at least one roof photo first.")
            else:
                if uploaded_images:
                    ss["roof_images"] = [
                        {
                            "name": f.name,
                            "data": f.getvalue(),
                            "type": f.type,
                        }
                        for f in uploaded_images
                    ]

                st.success("Roof photos saved.")

    with clear_col:
        st.button(
            "Remove saved photos",
            on_click=lambda: ss.update(roof_images=[]),
            disabled=not ss["roof_images"],
            key="clear_roof",
            **BTN_FULL,
        )

    nav_row(
        back="Site Assessment",
        forward="Solar Prediction",
        forward_disabled=not ss["roof_images"],
    )


# =========================================================
# SOLAR PREDICTION
# =========================================================

elif page == "Solar Prediction":

    page_header(
        "Solar Prediction",
        "See how much energy a system could generate and what it could save you.",
        step=3,
    )

    site_info = ss["site_info"]

    section_heading("Property", "Details used to produce the prediction.")

    property_overview(site_info)

    st.write("")

    section_heading("Performance summary")

    with st.container(border=True):
        st.markdown(
            badge("Prediction model not connected yet", "pending"),
            unsafe_allow_html=True,
        )
        st.write("")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Recommended capacity", "—")
        col2.metric("Monthly generation", "—")
        col3.metric("Monthly savings", "—")
        col4.metric("Payback period", "—")

    st.write("")

    section_heading(
        "Energy generation",
        "Projected solar production across the year.",
    )

    with st.container(border=True):
        placeholder(
            "Monthly generation chart",
            "This chart will appear once the prediction model is connected.",
        )

    st.write("")

    section_heading("How savings are evaluated")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("Electricity bill savings")
            st.write(
                "The reduction in your monthly bill once part of your "
                "usage is supplied by the solar system."
            )

    with col2:
        with st.container(border=True):
            st.subheader("Investment recovery")
            st.write(
                "The time it takes for your savings to cover the "
                "upfront installation cost."
            )

    nav_row(back="Roof Analysis", forward="Cost Estimation")


# =========================================================
# COST ESTIMATION
# =========================================================

elif page == "Cost Estimation":

    page_header(
        "Cost Estimation",
        "Choose your equipment and installation type to prepare a budget.",
        step=4,
    )

    site_info = ss["site_info"]
    saved_cost = ss["cost_requirements"]

    section_heading("Property", "Details this estimate is based on.")

    property_overview(site_info)

    st.write("")

    section_heading(
        "System configuration",
        "Select the main requirements for your installation.",
    )

    with st.container(border=True):
        col1, col2 = st.columns(2)

        with col1:
            capacity = st.number_input(
                "System capacity (kW)",
                min_value=0.0,
                max_value=1000.0,
                value=float(saved_cost.get("capacity", 0.0)),
                step=0.5,
                help="Total rated output of the solar panels.",
            )

            panel_options = ["Monocrystalline", "Polycrystalline", "TOPCon"]

            panel_type = st.selectbox(
                "Solar panel type",
                panel_options,
                index=panel_options.index(
                    saved_cost.get("panel_type", "Monocrystalline")
                ),
                help=(
                    "Monocrystalline: efficient and common for homes. "
                    "Polycrystalline: lower cost, slightly lower efficiency. "
                    "TOPCon: newer high-efficiency cell design."
                ),
            )

        with col2:
            inverter_options = ["On-Grid", "Off-Grid", "Hybrid"]

            inverter_type = st.selectbox(
                "Inverter type",
                inverter_options,
                index=inverter_options.index(
                    saved_cost.get("inverter_type", "On-Grid")
                ),
                help=(
                    "On-Grid: connected to the grid, no batteries. "
                    "Off-Grid: runs on batteries only. "
                    "Hybrid: grid-connected with battery backup."
                ),
            )

            installation_options = ["Residential", "Commercial", "Industrial"]

            default_installation = PROPERTY_TO_INSTALLATION.get(
                site_info.get("property_type"), "Residential"
            )

            installation_type = st.selectbox(
                "Installation type",
                installation_options,
                index=installation_options.index(
                    saved_cost.get("installation_type", default_installation)
                ),
            )

    st.write("")

    section_heading(
        "Estimated cost",
        "The breakdown will be calculated once equipment pricing is connected.",
    )

    with st.container(border=True):
        st.markdown(
            badge("Pricing not connected yet", "pending"),
            unsafe_allow_html=True,
        )
        st.write("")

        col1, col2, col3 = st.columns(3)

        col1.metric("Equipment", "—")
        col2.metric("Installation", "—")
        col3.metric("Total estimate", "—")

    st.write("")

    if st.button("Save system requirements", type="primary", **BTN_FULL):
        if capacity <= 0:
            st.error("Enter a system capacity greater than 0 kW.")
        else:
            ss["cost_requirements"] = {
                "capacity": capacity,
                "panel_type": panel_type,
                "inverter_type": inverter_type,
                "installation_type": installation_type,
            }

            st.success("System requirements saved.")

    nav_row(back="Solar Prediction")


# =========================================================
# FOOTER
# =========================================================

st.write("")
st.caption("SolarAI provides planning estimates only. Figures are not a quotation.")