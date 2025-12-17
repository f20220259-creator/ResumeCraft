import streamlit as st
import subprocess
from utils import extract_text_from_pdf

# -------------------------------------------------
# Page Config
# -------------------------------------------------
st.set_page_config(
    page_title="ResumeCraft AI",
    page_icon="✨",
    layout="wide"
)

# -------------------------------------------------
# ADVANCED CSS (Colorful + Modern)
# -------------------------------------------------
st.markdown("""
<style>
/* Background gradient */
.stApp {
    background: linear-gradient(135deg, #667eea, #764ba2);
}

/* Main container */
.block-container {
    padding-top: 2rem;
}

/* Card style */
.card {
    background: white;
    padding: 25px;
    border-radius: 18px;
    box-shadow: 0px 10px 30px rgba(0,0,0,0.15);
    margin-bottom: 25px;
}

/* Title */
.title {
    font-size: 48px;
    font-weight: 800;
    color: white;
}

/* Subtitle */
.subtitle {
    font-size: 20px;
    color: #e0e0ff;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #ff512f, #f09819);
    color: white;
    border-radius: 12px;
    height: 3em;
    font-size: 18px;
    font-weight: bold;
    border: none;
}

/* Text areas */
textarea {
    border-radius: 12px !important;
}

/* Section headers */
.section-title {
    font-size: 26px;
    font-weight: 700;
    color: #4b0082;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.markdown('<div class="title">✨ ResumeCraft AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">AI-powered Job-Specific Resume Generator using LLaMA-3 (Ollama)</div>',
    unsafe_allow_html=True
)

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------------------------
# SIDEBAR (EXTRA FEATURES)
# -------------------------------------------------
st.sidebar.header("⚙️ Controls")
model_choice = st.sidebar.selectbox("🧠 Model", ["LLaMA-3 (Local)"])
resume_strength = st.sidebar.slider("🔥 Resume Enhancement Level", 1, 5, 3)
show_stats = st.sidebar.checkbox("📊 Show Resume Stats", True)

st.sidebar.markdown("---")
st.sidebar.info(
    "💡 This system runs **locally** using open-source LLMs. "
    "No data leaves your machine."
)

# -------------------------------------------------
# MAIN LAYOUT
# -------------------------------------------------
col1, col2 = st.columns(2)

# -------------------------------------------------
# RESUME INPUT
# -------------------------------------------------
with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📄 Resume Input</div>', unsafe_allow_html=True)

    resume_text = ""
    resume_option = st.radio(
        "Choose input method",
        ["📂 Upload PDF", "✍️ Paste Text"],
        horizontal=True
    )

    if resume_option == "📂 Upload PDF":
        pdf = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
        if pdf:
            resume_text = extract_text_from_pdf(pdf)
            st.success("✅ Resume extracted successfully")

    else:
        resume_text = st.text_area(
            "Paste Resume Content",
            height=260,
            placeholder="Paste your resume here..."
        )

    st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------------------------
# JOB DESCRIPTION INPUT
# -------------------------------------------------
with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">🧾 Job Description</div>', unsafe_allow_html=True)

    jd_text = st.text_area(
        "Paste Job Description",
        height=300,
        placeholder="Paste the job description here..."
    )

    st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------------------------
# GENERATE BUTTON
# -------------------------------------------------
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">🚀 Generate Tailored Resume</div>', unsafe_allow_html=True)

generate = st.button("✨ Generate with AI")

if generate:
    if not resume_text.strip():
        st.error("❌ Please provide a resume.")
    elif not jd_text.strip():
        st.error("❌ Please provide a job description.")
    else:
        with st.spinner("🧠 LLaMA-3 is crafting your resume..."):
            prompt = f"""
You are an expert resume writer.

Enhancement level: {resume_strength}/5

TASK:
Rewrite the resume to strongly align with the job description.

RULES:
- Do NOT fabricate experience
- Preserve factual correctness
- Emphasize relevant skills & tools
- Improve ATS keyword alignment
- Use confident, professional tone

RESUME:
{resume_text}

JOB DESCRIPTION:
{jd_text}

OUTPUT FORMAT:
Summary
Skills
Experience
Projects (if applicable)
"""

            result = subprocess.run(
                ["ollama", "run", "llama3"],
                input=prompt,
                text=True,
                capture_output=True
            )

        st.success("🎉 Resume generated successfully!")

        # ---------------- OUTPUT ----------------
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📌 Tailored Resume</div>', unsafe_allow_html=True)

        st.text_area(
            "AI-Generated Resume",
            result.stdout,
            height=450
        )

        if show_stats:
            st.markdown("### 📊 Resume Insights")
            colA, colB, colC = st.columns(3)
            colA.metric("📝 Resume Length", f"{len(result.stdout.split())} words")
            colB.metric("🎯 JD Keywords", f"{len(jd_text.split())}")
            colC.metric("⚡ Enhancement Level", resume_strength)

        st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------------------------
# FOOTER
# -------------------------------------------------
st.markdown("<br>", unsafe_allow_html=True)
st.caption(
    "🚀 ResumeCraft AI | CS F376 Design Project | Open-Source • Local • Privacy-Preserving"
)
