"""PolicyPilot - Streamlit MVP.   Run:  streamlit run app.py"""
import time
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from agents import (PolicyAgent, WorkerAgent, llm_available,  # noqa: E402
                    overall_status, sample_draft, find_contradictions)

st.set_page_config(page_title="PolicyPilot", page_icon="🛡️", layout="wide")
# =====================================================
# POLICYPILOT - PREMIUM ENTERPRISE UI
# Theme: Deep Navy + Professional Teal + Cool White
# =====================================================

st.markdown("""
<style>

/* =================================
   1. COLOR PALETTE
================================= */

:root {
    --navy: #101D35;
    --navy-light: #172B4D;
    --teal: #0F766E;
    --teal-dark: #115E59;
    --teal-muted: #6B9691;
    --background: #F4F7FB;
    --white: #FFFFFF;
    --text: #172B4D;
    --muted: #64748B;
    --border: #E2E8F0;
    --green: #15803D;
    --red: #DC2626;
    --amber: #D97706;
}

/* =================================
   2. MAIN APPLICATION
================================= */

.stApp {
    background-color: #F4F7FB !important;
    color: #172B4D !important;
    font-family: sans-serif;
}

.block-container {
    max-width: 1200px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* =================================
   3. HEADER AND HEADINGS
================================= */

header[data-testid="stHeader"] {
    background-color: transparent;
}

h1 {
    color: #101D35 !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2, h3 {
    color: #101D35 !important;
    font-weight: 700 !important;
}

.stApp p,
.stApp .stMarkdown,
.stApp label,
.stApp [data-testid="stWidgetLabel"] {
    color: #172B4D !important;
}

/* =================================
   4. SIDEBAR
================================= */

section[data-testid="stSidebar"] {
    background-color: #101D35 !important;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #F1F5F9 !important;
}

/* =================================
   5. ALL BUTTONS
================================= */

/* Normal and primary buttons */

.stApp div[data-testid="stButton"] > button,
.stApp div[data-testid="stFormSubmitButton"] > button {
    background-color: #0F766E !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #0F766E !important;
    border-radius: 10px !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    min-height: 44px !important;
    padding: 10px 20px !important;
    opacity: 1 !important;
    box-shadow: 0 2px 5px rgba(15,118,110,0.12);
    transition: all 0.2s ease;
}

/* Button hover */

.stApp div[data-testid="stButton"] > button:not(:disabled):hover,
.stApp div[data-testid="stFormSubmitButton"] > button:not(:disabled):hover {
    background-color: #115E59 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border-color: #115E59 !important;
    box-shadow: 0 4px 10px rgba(15,118,110,0.2);
}

/* Disabled buttons */

.stApp div[data-testid="stButton"] > button:disabled,
.stApp div[data-testid="stFormSubmitButton"] > button:disabled {
    background-color: #6B9691 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #6B9691 !important;
    opacity: 1 !important;
    cursor: not-allowed !important;
    box-shadow: none !important;
}

/* Button icons and inner text */

.stApp div[data-testid="stButton"] button *,
.stApp div[data-testid="stFormSubmitButton"] button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* =================================
   6. INPUT FIELDS
================================= */

.stApp input,
.stApp textarea {
    background-color: #FFFFFF !important;
    color: #172B4D !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 9px !important;
}

.stApp input:focus,
.stApp textarea:focus {
    border-color: #0F766E !important;
    box-shadow: 0 0 0 1px #0F766E !important;
}

/* Input placeholders */

.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #64748B !important;
    opacity: 1 !important;
}

/* =================================
   7. METRIC CARDS
================================= */

div[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 18px;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(16,29,53,0.04);
}

div[data-testid="stMetricLabel"] {
    color: #64748B !important;
}

div[data-testid="stMetricValue"] {
    color: #101D35 !important;
    font-weight: 700 !important;
}

/* =================================
   8. TABS
================================= */

.stTabs [data-baseweb="tab"] {
    color: #64748B !important;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #0F766E !important;
}

/* =================================
   9. ALERTS - LIGHT MODE FIX
================================= */

div[data-testid="stAlert"] {
    background-color: #101D35 !important;
    border: 1px solid #263B59 !important;
    border-radius: 12px !important;
}

/* Alert text */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div {
    color: #172B4D !important;
}

/* Alert icon */
div[data-testid="stAlert"] svg {
    color: #0F766E !important;
    fill: #0F766E !important;
}

/* =================================
   10. EXPANDERS
================================= */

div[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 10px !important;
}

/* =================================
   11. SELECT BOXES
================================= */

.stApp div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border-color: #CBD5E1 !important;
    border-radius: 9px !important;
}

/* =================================
   12. CHECKBOXES AND TOGGLES
================================= */

.stApp [data-testid="stCheckbox"] label,
.stApp [data-testid="stToggle"] label {
    color: #172B4D !important;
}

/* =================================
   13. DIVIDERS
================================= */

hr {
    border-color: #E2E8F0 !important;
}

/* =================================
   14. LINKS
================================= */

.stApp a {
    color: #0F766E !important;
}

/* =================================
   15. MOBILE RESPONSIVENESS
================================= */

@media screen and (max-width: 768px) {

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
        padding-top: 1.5rem;
    }

    h1 {
        font-size: 2rem !important;
    }

    h2 {
        font-size: 1.5rem !important;
    }

    .stApp div[data-testid="stButton"] > button {
        width: 100%;
    }
}

/* =====================================
   FINAL FIX: DARK NAVY ALERT TEXT
===================================== */

.stApp div[data-testid="stAlert"] {
    background-color: #101D35 !important;
    border: 1px solid #263B59 !important;
    border-radius: 12px !important;
}

/* Make ALL alert text visible */
.stApp div[data-testid="stAlert"] p,
.stApp div[data-testid="stAlert"] span,
.stApp div[data-testid="stAlert"] 
[data-testid="stMarkdownContainer"],
.stApp div[data-testid="stAlert"] 
[data-testid="stMarkdownContainer"] p {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* Alert icon */
.stApp div[data-testid="stAlert"] svg {
    color: #7DD3FC !important;
}

/* Alert links */
.stApp div[data-testid="stAlert"] a {
    color: #7DD3FC !important;
}

/* =====================================
   LIGHT MODE - ALERT STYLING
===================================== */

.stApp div[data-testid="stAlert"] {
    background-color: #101D35 !important;
    border: 1px solid #263B59 !important;
    border-radius: 12px !important;
}

/* Alert text */
.stApp div[data-testid="stAlert"] p,
.stApp div[data-testid="stAlert"] span,
.stApp div[data-testid="stAlert"]
[data-testid="stMarkdownContainer"],
.stApp div[data-testid="stAlert"]
[data-testid="stMarkdownContainer"] p {
    color: #172B4D !important;
    -webkit-text-fill-color: #172B4D !important;
}

/* Alert icons */
.stApp div[data-testid="stAlert"] svg {
    color: #0F766E !important;
}

/* Alert links */
.stApp div[data-testid="stAlert"] a {
    color: #0F766E !important;
}

/* =================================
   END OF POLICYPILOT UI THEME
================================= */

</style>
""", unsafe_allow_html=True)

# =====================================================
# END OF CUSTOM UI STYLING
# =====================================================

NA = "Not Applicable"
ICON = {"Pass": "✅", "Violation": "❌", "Needs Review": "⚠️", NA: "➖"}
SEV_ORDER = {"High": 0, "Medium": 1, "Low": 2}

ss = st.session_state
for key, default in {"draft": "", "results": None, "status": None, "elapsed": None,
                     "run_check": False, "pending_draft": None, "history": []}.items():
    ss.setdefault(key, default)

# Must happen BEFORE the text_area widget is created
if ss.pending_draft is not None:
    ss.draft = ss.pending_draft
    ss.pending_draft = None

# ------------------------------------------------------------ sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    has_key = llm_available()
    use_llm = st.toggle("Use Groq (real AI)", value=has_key, disabled=not has_key)
    if not has_key:
        st.caption("Demo mode: offline rule-based checks. Add GROQ_API_KEY in .env to use Groq.")
    show_na = st.toggle("Show non-applicable rules", value=False)
    if st.button("Load sample proposal (with deliberate problems)"):
        ss.pending_draft = sample_draft()
        ss.results = ss.status = None
        st.rerun()
    hist_box = st.container()

worker = WorkerAgent(use_llm)
policy = PolicyAgent(use_llm)


def run_check():
    results, start = [], time.time()
    try:
        with st.status("Checking against the knowledge base…", expanded=True) as box:
            for kind, payload in policy.check(ss.draft):
                if kind == "progress":
                    st.write(payload)
                else:
                    results.append(payload)
                    if payload["outcome"] != NA:
                        st.write(f"{ICON[payload['outcome']]} {payload['id']} "
                                 f"({payload['source']} {payload['section']}): {payload['outcome']}")
            box.update(label="Check complete", state="complete", expanded=False)
    except Exception as e:  # never show a false "Compliant" when something fails
        ss.results = ss.status = None
        st.error(f"The check failed: {e}. No verdict was produced. Please retry.")
        return
    ss.results = results
    ss.status = overall_status(results)
    ss.elapsed = time.time() - start
    ss.history.append({
        "time": datetime.now().strftime("%H:%M:%S"), "status": ss.status,
        "violations": sum(r["outcome"] == "Violation" for r in results)})


def build_report(draft, results, status):
    lines = ["# PolicyPilot Compliance Report",
             f"Generated: {datetime.now():%Y-%m-%d %H:%M}", "",
             f"**Overall status: {status}**", "", "## Reasoning trail"]
    for r in results:
        if r["outcome"] != NA:
            lines.append(f"- {r['id']} ({r['source']} {r['section']}): **{r['outcome']}**. {r['explanation']}")
    lines += ["", "## Findings"]
    for r in results:
        if r["outcome"] in ("Violation", "Needs Review"):
            lines += [f"### {r['id']} - {r['outcome']} ({r['severity']})",
                      f"- Rule ({r['source']} {r['section']}): {r['rule_text']}",
                      f"- Draft passage: {r['passage']}",
                      f"- Suggested fix: {r['fix']}", ""]
    lines += ["## Draft checked", "```", draft, "```", "",
              "_Decision support only. Not legal advice. Confirm high-stakes decisions with a human._"]
    return "\n".join(lines)


# ------------------------------------------------------------ header + input
st.title("🛡️ PolicyPilot")
st.caption("AI-Powered Compliance, Made Simple · Draft → Verify → Show → Fix")
st.info("Decision support only, not legal advice. For high-stakes decisions, have a human confirm.", icon="ℹ️")

st.subheader("1. Draft")
c1, c2 = st.columns([4, 1])
prompt = c1.text_input("Ask the Worker Agent to draft",
                       placeholder="Draft a proposal to onboard Vendor X for $250,000",
                       label_visibility="collapsed")
if c2.button("✍️ Draft", disabled=not prompt, use_container_width=True):
    try:
        with st.spinner("Worker Agent is drafting…"):
            ss.pending_draft = worker.draft(prompt)
        ss.results = ss.status = None
        st.rerun()
    except Exception as e:
        st.error(f"Drafting failed: {e}")

st.text_area("Proposal draft (paste text or edit)", key="draft", height=260)

_bad = find_contradictions(ss.draft)
if _bad:
    st.warning(
        "⚠️ **Contradictory line(s) in the draft:** they say something is already done but also mark it "
        "[PENDING]. A reader could believe it is done. Please fix the wording.\n\n"
        + "\n".join(f"- `{l[:140]}`" for l in _bad))

if st.button("🔍 Check Compliance", type="primary", disabled=not ss.draft.strip()):
    ss.run_check = True
if ss.run_check:
    ss.run_check = False
    run_check()

with hist_box:  # drawn after the check so the newest run is included
    if ss.history:
        st.subheader("🕑 History (this session)")
        for h in reversed(ss.history[-5:]):
            st.caption(f"{h['time']} · {h['status']} · {h['violations']} violation(s)")

# ------------------------------------------------------------ results
if ss.results is not None:
    results, status = ss.results, ss.status
    st.subheader("2. Result")

    if status == "Compliant":
        st.success("✅ **Compliant**: no violations found against the rules checked.")
    elif status == "Violations Found":
        st.error("❌ **Violations Found**: see the findings below.")
    elif status == "Needs Review":
        st.warning("⚠️ **Needs Review**: some checks need a human decision.")
    else:
        st.info("➖ **Out of Scope**: no rule in the knowledge base covers this document.")

    applicable = [r for r in results if r["outcome"] != NA]
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Rules checked", len(applicable))
    m2.metric("Violations", sum(r["outcome"] == "Violation" for r in results))
    m3.metric("Needs review", sum(r["outcome"] == "Needs Review" for r in results))
    m4.metric("Time", f"{ss.elapsed:.1f}s")

    tab_trail, tab_find, tab_rules = st.tabs(["🧭 Reasoning Trail", "🔎 Findings", "📚 Applicable Rules"])

    with tab_trail:
        for r in results:
            if r["outcome"] == NA and not show_na:
                continue
            st.markdown(f"{ICON[r['outcome']]} **{r['id']}**: checked against "
                        f"*{r['source']} {r['section']}* → **{r['outcome']}**")
            st.caption(r["explanation"])

    with tab_find:
        findings = sorted([r for r in results if r["outcome"] in ("Violation", "Needs Review")],
                          key=lambda r: SEV_ORDER[r["severity"]])
        if not findings:
            st.success("No findings. All applicable rules passed.")
        for r in findings:
            with st.expander(f"{ICON[r['outcome']]} {r['id']} · {r['outcome']} · {r['severity']} severity · "
                             f"{r['source']} {r['section']}"):
                left, right = st.columns(2)
                left.markdown("**Draft passage**")
                left.text(r["passage"] or "(none)")
                right.markdown("**Rule text**")
                right.text(r["rule_text"])
                st.markdown(f"**Why:** {r['explanation']}")
                st.markdown(f"**Suggested fix:** {r['fix']}")

    with tab_rules:
        st.dataframe(
            [{"Rule": r["id"], "Source": r["source"], "Section": r["section"],
              "Severity": r["severity"], "Outcome": f"{ICON[r['outcome']]} {r['outcome']}"}
             for r in results if show_na or r["outcome"] != NA],
            hide_index=True)

    # --------------------------------------------------- fix + export
    a, b = st.columns(2)
    if status in ("Violations Found", "Needs Review"):
        if a.button("🪄 Auto-fix with Worker Agent", type="primary", use_container_width=True):
            try:
                with st.spinner("Worker Agent is revising the draft…"):
                    ss.pending_draft = worker.revise(ss.draft, results)
                ss.run_check = True
                st.rerun()
            except Exception as e:
                st.error(f"Auto-fix failed: {e}")
    b.download_button("📄 Download report (.md)", data=build_report(ss.draft, results, status),
                      file_name="compliance_report.md", use_container_width=True)
