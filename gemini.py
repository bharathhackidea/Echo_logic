import os
from dotenv import load_dotenv
from google import genai

# -------------------------------
# Load .env file
# -------------------------------
load_dotenv()

# -------------------------------
# Read Gemini API Key
# -------------------------------
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("❌ GEMINI_API_KEY not found in .env file")

# -------------------------------
# Create Gemini Client
# -------------------------------
client = genai.Client(api_key=api_key)


# -------------------------------
# AI Document Analysis Function
# -------------------------------
def analyze_text(text):

    prompt = f"""
You are an AI Document Verification Expert.

Analyze the following document carefully.

Document:

{text}

Generate the report in the following format.

# 📄 Summary
Briefly summarize the document.

# ❗ Missing Information
List any missing or incomplete information.

# 🚩 Fake Document Indicators
Identify suspicious formatting, fake details, inconsistent data, spelling mistakes, tampering, or forged information.

# ⚠ Risk Score
Give a risk score from 0 to 100.

# ✅ Final Recommendation
State whether the document appears:

• Genuine
• Suspicious
• Fake

Explain your decision clearly.
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"❌ Gemini Error:\n\n{str(e)}"