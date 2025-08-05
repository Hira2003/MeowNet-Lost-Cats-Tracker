import streamlit as st
from datetime import datetime

# Set page config
st.set_page_config(page_title="MeowNet | 🐾 Lost & Found Cats", layout="centered")

# --- Custom CSS Styling ---
st.markdown("""
    <style>
        body {
            background-color: #f9f9f9;
        }
        .report-box {
            border: 1px solid #ddd;
            border-radius: 10px;
            padding: 15px;
            margin-bottom: 20px;
            background-color: #fff;
            box-shadow: 1px 2px 6px rgba(0, 0, 0, 0.1);
        }
        .report-title {
            font-weight: bold;
            color: #d94f4f;
            font-size: 20px;
        }
        .footer {
            text-align: center;
            color: #999;
            margin-top: 30px;
            font-size: 12px;
        }
    </style>
""", unsafe_allow_html=True)

# --- Title ---
st.title("🐾 MeowNet")
st.subheader("Lost & Found Cats Tracker")
st.markdown("Help the community locate and care for missing, stray, or sick cats.")

# --- Cat Report Form ---
with st.form("report_form"):
    st.markdown("### 📋 Report a Cat")
    report_type = st.selectbox("Report Type", ["Lost", "Found", "Stray / Sick"])
    name = st.text_input("Cat Name (optional)")
    description = st.text_area("Description", placeholder="Color, size, behavior, any collar?")
    location = st.text_input("Last Seen Location")
    image = st.file_uploader("Upload Cat Photo", type=["png", "jpg", "jpeg"])
    date = st.date_input("Date Seen or Lost", datetime.today())
    submitted = st.form_submit_button("Submit Report")

# --- Simulated Storage ---
if "reports" not in st.session_state:
    st.session_state.reports = []

# --- Handle Form Submission ---
if submitted:
    report = {
        "type": report_type,
        "name": name,
        "description": description,
        "location": location,
        "date": date.strftime("%Y-%m-%d"),
        "image": image,
    }
    st.session_state.reports.append(report)
    st.success("✅ Report submitted successfully!")

# --- Display Reports ---
st.markdown("## 📢 Recent Reports")
for report in reversed(st.session_state.reports):
    st.markdown('<div class="report-box">', unsafe_allow_html=True)
    st.markdown(f"<div class='report-title'>{report['type']} Cat</div>", unsafe_allow_html=True)
    if report["name"]:
        st.markdown(f"**Name:** {report['name']}")
    st.markdown(f"**Location:** {report['location']}")
    st.markdown(f"**Date:** {report['date']}")
    st.markdown(f"**Description:** {report['description']}")
    if report["image"]:
        st.image(report["image"], width=300)
    st.markdown('</div>', unsafe_allow_html=True)

# --- Footer ---
st.markdown('<div class="footer">MeowNet Prototype – built with ❤️ by Hira</div>', unsafe_allow_html=True)
