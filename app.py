import streamlit as st
import numpy as np
from PIL import Image
from ocr import extract_text
from gemini import analyze_text
from pdf_report import generate_pdf
from pdf_utils import pdf_to_images

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="AI Fake Document Detector",
    page_icon="🛡️",
    layout="wide"
)

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.title("📋 Navigation")
st.sidebar.write("🏠 Home")
st.sidebar.write("📂 Upload Document")
st.sidebar.write("📊 Verification Report")
st.sidebar.write("ℹ️ About")

# -------------------------------
# Main Title
# -------------------------------
st.title("🛡️ AI Fake Document Detector")

st.markdown("""
### AI-Powered Pre-Employment Document Verification

Upload a document and let AI verify it.

**Supported Files**
- 📄 JPG
- 📄 JPEG
- 📄 PNG
- 📄 PDF
""")

st.markdown("---")

# -------------------------------
# Upload Section
# -------------------------------

uploaded_file = st.file_uploader(
    "Upload Document",
    type=["jpg", "jpeg", "png", "pdf"]
)

# -------------------------------
# Process Uploaded File
# -------------------------------

if uploaded_file is not None:

    extracted_text = ""

    # -------------------------------
    # IMAGE
    # -------------------------------
    if uploaded_file.type.startswith("image"):

        st.success("✅ Image Uploaded Successfully")

        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded Image",
            width=500
        )

        image_np = np.array(image)

        with st.spinner("🔍 Extracting text..."):
            extracted_text = extract_text(image_np)

    # -------------------------------
    # PDF
    # -------------------------------
    elif uploaded_file.type == "application/pdf":

        st.success("✅ PDF Uploaded Successfully")

        images = pdf_to_images(uploaded_file)

        for page_no, image in enumerate(images):

            st.image(
                image,
                caption=f"Page {page_no+1}",
                width=500
            )

            image_np = np.array(image)

            with st.spinner(f"Reading Page {page_no+1}..."):
                page_text = extract_text(image_np)
                extracted_text += page_text + "\n\n"

    # -------------------------------
    # OCR Output
    # -------------------------------

    st.subheader("📄 OCR Extracted Text")

    st.text_area(
        "OCR Output",
        extracted_text,
        height=300
    )

    # -------------------------------
    # Gemini Analysis
    # -------------------------------

    with st.spinner("🤖 AI is analyzing the document..."):
        analysis = analyze_text(extracted_text)

    # -------------------------------
    # Verification Report
    # -------------------------------

    st.subheader("📊 Verification Report")

    st.markdown(analysis)

    # -------------------------------
    # Generate PDF Report
    # -------------------------------

    pdf_filename = generate_pdf(extracted_text, analysis)

    with open(pdf_filename, "rb") as pdf:

        st.download_button(
            label="📥 Download Verification Report",
            data=pdf,
            file_name="Verification_Report.pdf",
            mime="application/pdf"
        )