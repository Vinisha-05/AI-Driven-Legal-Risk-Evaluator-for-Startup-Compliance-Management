# app.py
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
from io import BytesIO
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from modules.preprocessing import preprocess_text
from modules.risk_identifier import identify_risks
from modules.compliance_checker import check_compliance
from modules.risk_scorer import calculate_risk_score, explain_risk
from modules.recommender import get_recommendations


# ------------------------------------------
# PAGE CONFIG
# ------------------------------------------
st.set_page_config(page_title="AI-Driven Legal Risk Evaluator", layout="wide", page_icon="⚖️")

# ------------------------------------------
# CUSTOM STYLING
# ------------------------------------------
st.markdown('''
<style>
html, body, [data-testid="stApp"] {
    background-color: #f8f9fa !important;
}

h1 {
    color: #000 !important;
    text-align: center !important;
    font-weight: 800 !important;
}

 h2, h3 {
    color: #000 !important;
    text-align: left !important;
    font-weight: 800 !important;
}

textarea, .stTextArea textarea {
    border-radius: 18px !important;
    border: 1.2px solid #d0d5dd !important;
    background: #fff;
    padding: 1rem !important;
    color: #000 !important;
}

.stButton>button {
    background: linear-gradient(90deg,#0d6efd,#0a58ca) !important;
    color: #fff !important;
    border-radius: 22px !important;
    padding: 0.9em 2.6em !important;
    font-weight: 700 !important;
    display: block !important;
    margin: 0 auto !important;
}

.stDownloadButton button {
    border-radius: 22px !important;
    background: #0d6efd !important;
    color: #fff !important;
    font-weight: 700 !important;
}

/* ✅ Center all dataframe boxes */
[data-testid="stDataFrameContainer"] {
    display: flex !important;
    justify-content: center;
    margin-left: auto;
    margin-right: auto;
    align-items: center !important;
    margin: 0 auto !important;
    }

/* ✅ Default width for most tables */
[data-testid="stDataFrame"] table {
    width: 55% !important;
    margin: 0 auto !important;
    border-radius: 12px !important;
}

/* ✅ Table Text */
[data-testid="stDataFrame"] th, [data-testid="stDataFrame"] td {
    text-align: center !important;
    padding: 0.7em 1em !important;
    color: #000 !important;
}

/* ✅ Compliance Results Table - Wider (80%) with text wrapping */
/* Target compliance tables by their headers */
[data-testid="stDataFrame"]:has(th:contains("Aspect")) table,
[data-testid="stDataFrame"]:has(th:contains("Compliance")) table,
[data-testid="stDataFrame"]:has(th:contains("Status")) table,
[data-testid="stDataFrame"]:has(th:contains("Compliance Item")) table,
[data-testid="stDataFrame"]:has(th:contains("Compliance Result")) table {
    width: 80% !important;
    margin: 0 auto !important;
    border-radius: 12px !important;
    table-layout: auto !important; /* Allow flexible column widths */
}

/* ✅ Text wrapping for Compliance table cells */
[data-testid="stDataFrame"]:has(th:contains("Aspect")) td,
[data-testid="stDataFrame"]:has(th:contains("Compliance")) td,
[data-testid="stDataFrame"]:has(th:contains("Status")) td,
[data-testid="stDataFrame"]:has(th:contains("Compliance Item")) td,
[data-testid="stDataFrame"]:has(th:contains("Compliance Result")) td {
    word-wrap: break-word !important;
    word-break: break-word !important;
    white-space: normal !important;
    max-width: none !important;
    overflow-wrap: break-word !important;
}

/* ✅ Center success/info/warning boxes */
[data-testid="stSuccess"], [data-testid="stWarning"], [data-testid="stInfo"] {
    margin: 0 auto !important;
    display: flex !important;
    justify-content: center !important;
    width: 70% !important;
}

</style>
''', unsafe_allow_html=True)

# ------------------------------------------
# PAGE TITLE
# ------------------------------------------
st.markdown("""
<h1>⚖️ AI-Driven Legal Risk Evaluator</h1>
<p style='text-align:center; color:#4a4e69; font-size:18px;'>Analyze your startup idea for potential <b>legal, ethical, and compliance risks</b> using AI & NLP.</p>
""", unsafe_allow_html=True)

# ------------------------------------------
# INPUT SECTION
# ------------------------------------------
idea = st.text_area("🧠 Enter your startup idea:", height=200, placeholder="Describe your startup idea...")

# Helper for display normalization
def _display_value(v):
    try:
        x = float(v)
    except:
        return "0/100"
    if x > 1:
        pct = round(x, 2)
    else:
        pct = round(x * 100, 2)
    return f"{pct}/100"


# ------------------------------------------
# MAIN ANALYSIS LOGIC
# ------------------------------------------
if st.button("🔍 Analyze Risks"):
    if not idea.strip():
        st.warning("Please enter a valid startup description.")
    else:
        with st.spinner("🔎 Analyzing your idea... please wait..."):
            processed = preprocess_text(idea)
            risks = identify_risks(processed["clean_text"])
            if not risks:
                st.success("✅ No significant risks found.")
                st.stop()

            compliance = check_compliance(risks)
            score = calculate_risk_score(risks)
            explanation = explain_risk(idea)
            recommendations = get_recommendations(risks.keys())

        st.success("🎉 Analysis complete! Scroll below to view results.")

        # ------------------------------------------
        # IDENTIFIED RISKS
        # ------------------------------------------
        st.markdown("<h3>📋 Identified Risks:</h3>", unsafe_allow_html=True)
        risks_df = pd.DataFrame({
            "Risk": [r.title() for r in risks.keys()],
            "Risk Score": [_display_value(s) for s in risks.values()]
        })
        st.dataframe(risks_df, use_container_width=False, hide_index=True)

        # ------------------------------------------
        # VISUALIZATIONS
        # ------------------------------------------
        st.divider()
        st.markdown("<h3>📈 Risk Visualizations</h3>", unsafe_allow_html=True)
        risk_df = pd.DataFrame({"Risk": list(risks.keys()), "Score": list(risks.values())})
        risk_df["Risk"] = risk_df["Risk"].str.title()
        risk_df = risk_df.sort_values("Score", ascending=False).set_index("Risk")

        col1, col2 = st.columns(2)
        with col1:
            st.caption("Risk scores by category")
            st.bar_chart(risk_df[["Score"]])

        with col2:
            st.caption("Risk contribution (%)")
            fig, ax = plt.subplots(figsize=(5, 5), dpi=120)
            wedges, texts, autotexts = ax.pie(
                risk_df["Score"],
                labels=risk_df.index,
                autopct="%1.1f%%",
                startangle=140,
                counterclock=False,
                textprops={"fontsize": 10, "weight": "bold"}
            )
            ax.axis("equal")
            st.pyplot(fig, use_container_width=False)
            plt.close(fig)
        st.divider()

        # ------------------------------------------
        # COMPLIANCE TABLE (slightly wider)
        # ------------------------------------------
        st.markdown("<h3>📘 Compliance Results:</h3>", unsafe_allow_html=True)
        if isinstance(compliance, dict):
            compliance_df = pd.DataFrame({
                "Aspect": [k.title() for k in compliance.keys()],
                "Status": [str(v) for v in compliance.values()]
            })
        elif isinstance(compliance, list):
            compliance_df = pd.DataFrame({"Compliance Item": [str(item) for item in compliance]})
        else:
            compliance_df = pd.DataFrame({"Compliance Result": [str(compliance)]})
        st.dataframe(compliance_df, use_container_width=True, hide_index=True)

        # ------------------------------------------
        # RISK SCORE
        # ------------------------------------------
        st.markdown("<h3>📊 Overall Risk Score:</h3>", unsafe_allow_html=True)
        score_display = f"{round(float(score), 2)}/100"
        score_df = pd.DataFrame({"Metric": ["Final Risk Score"], "Value": [score_display]})
        st.dataframe(score_df, use_container_width=False, hide_index=True)

        # ------------------------------------------
        # EXPLAINABILITY
        # ------------------------------------------
        st.markdown("<h3>💬 Explainability Insights (LIME):</h3>", unsafe_allow_html=True)
        explanation_df = pd.DataFrame({"Insight": [str(explanation)]})
        st.dataframe(explanation_df, use_container_width=False, hide_index=True)

        # ------------------------------------------
        # RECOMMENDATIONS
        # ------------------------------------------
        st.markdown("<h3>🛡️ Recommendations:</h3>", unsafe_allow_html=True)
        recommendations_df = pd.DataFrame({
            "Risk Area": [r.title() for r in recommendations.keys()],
            "Recommendation": [rec for rec in recommendations.values()]
        })
        st.dataframe(recommendations_df, use_container_width=False, hide_index=True)

        # ------------------------------------------
        # PDF GENERATION
        # ------------------------------------------
        def generate_pdf():
            buffer = BytesIO()
            doc = SimpleDocTemplate(buffer, pagesize=A4)
            styles = getSampleStyleSheet()
            story = []
            story.append(Paragraph("<b>AI-Driven Legal Risk Evaluator Report</b>", styles['Title']))
            story.append(Spacer(1, 12))
            story.append(Paragraph(f"Generated on: {datetime.now().strftime('%d %B %Y, %I:%M %p')}", styles['Normal']))
            story.append(Spacer(1, 12))
            story.append(Paragraph("<b>Startup Idea:</b>", styles['Heading3']))
            story.append(Paragraph(idea, styles['BodyText']))
            story.append(Spacer(1, 12))
            story.append(Paragraph("<b>Identified Risks:</b>", styles['Heading3']))
            risk_data = [[r.title(), _display_value(s)] for r, s in risks.items()]
            risk_table = Table([["Risk", "Risk Level"]] + risk_data)
            risk_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige)
            ]))
            story.append(risk_table)
            story.append(Spacer(1, 12))
            story.append(Paragraph("<b>Compliance Results:</b>", styles['Heading3']))
            for key, val in compliance_df.items():
                story.append(Paragraph(f"{key}: {val}", styles['BodyText']))
            story.append(Spacer(1, 12))
            story.append(Paragraph(f"<b>Overall Risk Score:</b> {score_display}", styles['BodyText']))
            story.append(Spacer(1, 12))
            story.append(Paragraph("<b>Explainability Insights:</b>", styles['Heading3']))
            story.append(Paragraph(str(explanation), styles['BodyText']))
            story.append(Spacer(1, 12))
            story.append(Paragraph("<b>Recommendations:</b>", styles['Heading3']))
            rec_data = [[r.title(), rec] for r, rec in recommendations.items()]
            rec_table = Table([["Risk Area", "Recommendation"]] + rec_data)
            rec_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('BACKGROUND', (0, 1), (-1, -1), colors.lavender)
            ]))
            story.append(rec_table)
            doc.build(story)
            pdf = buffer.getvalue()
            buffer.close()
            return pdf

        pdf_data = generate_pdf()
        st.download_button("📄 Download Full Report (PDF)", data=pdf_data, file_name="Legal_Risk_Report.pdf", mime="application/pdf")

# ------------------------------------------
# FOOTER
# ------------------------------------------
st.markdown("---")
st.caption("© 2025 Ethical AI Systems | AI-Driven Legal Risk Evaluator | Streamlit, SpaCy, Hugging Face, Experta & LIME")
