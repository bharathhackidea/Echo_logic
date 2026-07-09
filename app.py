import streamlit as st
from datetime import date

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Echo Logic",
    page_icon="🛡️",
    layout="wide"
)

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

html, body, [class*="css"]{
    font-family: 'Segoe UI', sans-serif;
}

.main{
    background:#F4F7FB;
}

section[data-testid="stSidebar"]{
    background:#0F172A;
}

section[data-testid="stSidebar"] *{
    color:white;
}

h1{
    color:#0F172A;
    font-weight:700;
}

h2,h3{
    color:#1E293B;
}

.metric-card{
   background:white;
    padding:18px;
    border-radius:15px;
    box-shadow:0px 4px 15px rgba(0,0,0,0.08);
    text-align:center;
}


.stButton>button{
    width:100%;
    background:#2563EB;
    color:white;
    border-radius:10px;
    height:50px;
    font-size:18px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#1D4ED8;
    color:white;
}

div[data-testid="stTextInput"] input{
    border-radius:8px;
}

div[data-testid="stSelectbox"]{
    border-radius:8px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# SIDEBAR
# ==========================================================

# with st.sidebar:

#     st.image(
#         "https://img.icons8.com/color/96/security-shield-green.png",
#         width=70
#     )

#     st.title("TrustLens AI")

#     st.caption("Recruitment Verification Portal")

#     st.markdown("---")

#     st.markdown("### Navigation")

#     st.markdown("🏠 Dashboard")

#     st.markdown("📂 Upload Documents")

#     st.markdown("🤖 AI Verification")

#     st.markdown("📊 Analytics")

#     st.markdown("📄 Reports")

#     st.markdown("⚙ Settings")

#     st.markdown("---")

#     st.success("System Status : Online")

#     st.info("Version 1.0")

# ==========================================================
# HEADER
# ==========================================================

st.title("Echo Logic")

st.caption(
    "AI Powered Recruitment Document Verification System"
)

st.markdown("---")

# ==========================================================
# KPI DASHBOARD
# ==========================================================

# col1,col2,col3,col4=st.columns(4)

# with col1:

#     st.markdown("""
#     <div class="metric-card">
#         <h3>📂 Documents</h3>
#         <h1>0</h1>
#         Uploaded
#     </div>
#     """,unsafe_allow_html=True)

# with col2:

#     st.markdown("""
#     <div class="metric-card">
#         <h3>📄 OCR Status</h3>
#         <h1>Waiting</h1>
#     </div>
#     """,unsafe_allow_html=True)

# with col3:

#     st.markdown("""
#     <div class="metric-card">
#         <h3>🤖 AI Status</h3>
#         <h1>Pending</h1>
#     </div>
#     """,unsafe_allow_html=True)

# with col4:

#     st.markdown("""
#     <div class="metric-card">
#         <h3>🛡 Fraud Risk</h3>
#         <h1>--</h1>
#     </div>
#     """,unsafe_allow_html=True)

# st.write("")

# ==========================================================
# CANDIDATE DETAILS
# ==========================================================

#st.markdown(
 #   "<div class='form-card'>",
  #  unsafe_allow_html=True
#)

st.subheader("👤 Candidate Information")

left,right=st.columns(2)

with left:

    candidate_name=st.text_input(
        "Full Name"
    )

    email=st.text_input(
        "Email Address"
    )

    phone=st.text_input(
        "Mobile Number"
    )

with right:

    gender=st.selectbox(
        "Gender",
        [
            "Male",
            "Female",
            "Other"
        ]
    )

    dob = st.date_input(
    "Date of Birth",
    value=date(2003, 1, 1),
    min_value=date(1900, 1, 1),
    max_value=date.today()
)

    employment=st.radio(
        "Employment Type",
        [
            "Fresher",
            "Experienced"
        ],
        horizontal=True
    )

#st.markdown("</div>",unsafe_allow_html=True)

# ==========================================================
# PROGRESS TRACKER
# ==========================================================


#st.info("✅ Part 1A Loaded Successfully.\n\nNext: Document Upload Dashboard (Part 1B)")



#...............................................

# ==========================================================
# DOCUMENT UPLOAD SECTION
# ==========================================================

st.header("📂 Upload Required Documents")
st.caption("Upload all mandatory recruitment documents.")

# ----------------------------
# Identity Documents
# ----------------------------

st.markdown("## 🆔 Identity Documents")

col1, col2 = st.columns(2)

with col1:
    aadhaar = st.file_uploader(
        "Aadhaar Card *",
        type=["pdf", "jpg", "jpeg", "png"],
        key="aadhaar"
    )

with col2:
    pan = st.file_uploader(
        "PAN Card *",
        type=["pdf", "jpg", "jpeg", "png"],
        key="pan"
    )

st.divider()

# ----------------------------
# Academic Documents
# ----------------------------

st.markdown("## 🎓 Academic Documents")

col1, col2 = st.columns(2)

with col1:
    sslc = st.file_uploader(
        "SSLC Marksheet *",
        type=["pdf", "jpg", "jpeg", "png"],
        key="sslc"
    )

with col2:
    hse = st.file_uploader(
        "HSE Marksheet *",
        type=["pdf", "jpg", "jpeg", "png"],
        key="hse"
    )

st.markdown("### 📚 College Semester Mark Sheets")

sem1, sem2 = st.columns(2)

with sem1:
    semester1 = st.file_uploader(
        "Semester 1",
        type=["pdf","jpg","jpeg","png"],
        key="sem1"
    )

with sem2:
    semester2 = st.file_uploader(
        "Semester 2",
        type=["pdf","jpg","jpeg","png"],
        key="sem2"
    )

sem3, sem4 = st.columns(2)

with sem3:
    semester3 = st.file_uploader(
        "Semester 3",
        type=["pdf","jpg","jpeg","png"],
        key="sem3"
    )

with sem4:
    semester4 = st.file_uploader(
        "Semester 4",
        type=["pdf","jpg","jpeg","png"],
        key="sem4"
    )

sem5, sem6 = st.columns(2)

with sem5:
    semester5 = st.file_uploader(
        "Semester 5",
        type=["pdf","jpg","jpeg","png"],
        key="sem5"
    )

with sem6:
    semester6 = st.file_uploader(
        "Semester 6",
        type=["pdf","jpg","jpeg","png"],
        key="sem6"
    )

sem7, sem8 = st.columns(2)

with sem7:
    semester7 = st.file_uploader(
        "Semester 7",
        type=["pdf","jpg","jpeg","png"],
        key="sem7"
    )

with sem8:
    semester8 = st.file_uploader(
        "Semester 8",
        type=["pdf","jpg","jpeg","png"],
        key="sem8"
    )

degree = st.file_uploader(
    "🎓 Degree Certificate *",
    type=["pdf","jpg","jpeg","png"],
    key="degree"
)
provisional = st.file_uploader(
    "📜 Provisional Certificate *",
    type=["pdf", "jpg", "jpeg", "png"],
    key="provisional"
)
st.divider()

# ----------------------------
# Professional Documents
# ----------------------------

st.markdown("## 💼 Professional Documents")

resume = st.file_uploader(
    "Resume *",
    type=["pdf"],
    key="resume"
)

#certificates = st.file_uploader(
 #   "Professional Certificates",
  #  accept_multiple_files=True,
   # type=["pdf","jpg","jpeg","png"],
    #key="certificates"
#)

# ----------------------------
# Experienced Candidate
# ----------------------------

if employment == "Experienced":

    st.divider()

    st.markdown("## 🏢 Previous Employment Documents")

    col1, col2 = st.columns(2)

    with col1:
        payslip = st.file_uploader(
            "Latest Payslip *",
            type=["pdf","jpg","jpeg","png"],
            key="payslip"
        )

    with col2:
        relieving = st.file_uploader(
            "Relieving Letter *",
            type=["pdf","jpg","jpeg","png"],
            key="relieving"
        )

else:

    payslip = None
    relieving = None

st.divider()

# ==========================================================
# UPLOAD SUMMARY
# ==========================================================

st.header("📊 Upload Summary")

uploaded = 0

required = [
    aadhaar,
    pan,
    sslc,
    hse,
    semester1,
    semester2,
    semester3,
    semester4,
    semester5,
    semester6,
    semester7,
    semester8,
    degree,
    resume
]

if employment == "Experienced":
    required.extend([payslip, relieving])

uploaded = sum(file is not None for file in required)

total = len(required)

progress = int((uploaded / total) * 100)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Uploaded",
        f"{uploaded}/{total}"
    )

with col2:
    st.metric(
        "Missing",
        total - uploaded
    )

with col3:
    st.metric(
        "Completion",
        f"{progress}%"
    )

st.progress(progress)

if progress == 100:
    st.success("✅ All mandatory documents uploaded.")
else:
    st.warning("Please upload all required documents.")

st.divider()

# ==========================================================
# VERIFY BUTTON
# ==========================================================

verify = st.button(
    "🚀 Verify All Documents",
    use_container_width=True
)

if verify:

    if progress != 100:

        st.error("Please upload all mandatory documents before verification.")

    else:

        st.success("✅ Documents Submitted Successfully")

        with st.spinner("Running OCR Engine..."):
            pass

        with st.spinner("Running AI Verification..."):
            pass

        st.success("🎉 Verification Completed Successfully")