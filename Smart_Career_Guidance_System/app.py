import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from utils.predict import predict_career
from utils.career_skills import career_requirements
from utils.career_roadmap import career_roadmaps
from utils.career_description import career_descriptions
from utils.career_info import career_info
from utils.learning_resources import learning_resources

st.set_page_config(
    page_title="Smart Career Guidance System",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Smart Career Guidance System")

st.markdown("""
Discover the best career path based on your skills and interests using Machine Learning.
""")

st.sidebar.title("📌 About")

st.sidebar.info(
    """
    Smart Career Guidance System

    Features:
    ✅ Career Prediction
    ✅ Compatibility Score
    ✅ Skill Gap Analysis
    ✅ Career Roadmap
    ✅ Dashboard
    ✅ Skill Match Analysis
    ✅ Salary Insights
    ✅ Certifications
    ✅ Top Hiring Companies
    ✅ Learning Resources
    """
)

# ---------------- USER INPUT ----------------

name = st.text_input(
    "👤 Enter Your Name"
)

col1, col2 = st.columns(2)

with col1:

    skills = st.text_area(
        "Enter Your Skills",
        placeholder="Python, SQL, Statistics"
    )

with col2:

    interests = st.text_area(
        "Enter Your Interests",
        placeholder="Data Analysis, AI"
    )

# ---------------- PREDICTION ----------------

if st.button("Predict Career"):

    if skills and interests:

        career, confidence = predict_career(
            skills,
            interests
        )

        st.success(
            f"🎯 {name}, your recommended career is: {career}"
        )

        # ---------------- DESCRIPTION ----------------

        st.subheader("📖 Career Description")

        st.info(
            career_descriptions.get(
                career,
                "No description available."
            )
        )

        # ---------------- SALARY ----------------

        st.subheader("💰 Average Salary")

        salary = career_info.get(
            career,
            {}
        ).get(
            "salary",
            "Not Available"
        )

        st.success(
            salary
        )

        # ---------------- SKILL ANALYSIS ----------------

        required_skills = career_requirements.get(
            career,
            []
        )

        missing_skills = []

        for skill in required_skills:

            if skill.lower() not in skills.lower():

                missing_skills.append(
                    skill
                )

        matched_skills = (
            len(required_skills)
            - len(missing_skills)
        )

        readiness_score = 0

        if len(required_skills) > 0:

            readiness_score = round(
                (
                    matched_skills
                    / len(required_skills)
                ) * 100,
                2
            )

        # ---------------- METRICS ----------------

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "Compatibility Score",
                f"{confidence}%"
            )

        with col2:

            st.metric(
                "Matched Skills",
                matched_skills
            )

        with col3:

            st.metric(
                "Missing Skills",
                len(missing_skills)
            )

        with col4:

            st.metric(
                "Readiness Score",
                f"{readiness_score}%"
            )

        st.progress(
            min(
                int(confidence),
                100
            )
        )

        # ---------------- CONFIDENCE ----------------

        if confidence >= 80:

            st.info(
                "🟢 Confidence Level: High"
            )

        elif confidence >= 60:

            st.warning(
                "🟡 Confidence Level: Medium"
            )

        else:

            st.error(
                "🔴 Confidence Level: Low"
            )

        # ---------------- PIE CHART ----------------

        st.subheader(
            "📈 Skill Match Analysis"
        )

        pie_chart = go.Figure(
            data=[
                go.Pie(
                    labels=[
                        "Matched Skills",
                        "Missing Skills"
                    ],
                    values=[
                        matched_skills,
                        len(missing_skills)
                    ]
                )
            ]
        )

        st.plotly_chart(
            pie_chart,
            use_container_width=True
        )

        # ---------------- SKILL GAP ----------------

        st.subheader(
            "🛠 Missing Skills"
        )

        if missing_skills:

            for skill in missing_skills:

                st.write(
                    f"❌ {skill}"
                )

        else:

            st.success(
                "You already have all required skills!"
            )

        # ---------------- ROADMAP ----------------

        st.subheader(
            "🗺 Career Roadmap"
        )

        roadmap = career_roadmaps.get(
            career,
            []
        )

        for step in roadmap:

            st.write(
                f"➡️ {step}"
            )

        # ---------------- CERTIFICATIONS ----------------

        st.subheader(
            "📜 Recommended Certifications"
        )

        certifications = career_info.get(
            career,
            {}
        ).get(
            "certifications",
            []
        )

        for cert in certifications:

            st.write(
                f"✅ {cert}"
            )

        # ---------------- COMPANIES ----------------

        st.subheader(
            "🏢 Top Companies Hiring"
        )

        companies = career_info.get(
            career,
            {}
        ).get(
            "companies",
            []
        )

        for company in companies:

            st.write(
                f"🏢 {company}"
            )

        # ---------------- LEARNING RESOURCES ----------------

        st.subheader(
            "📚 Learning Resources"
        )

        resources = learning_resources.get(
            career,
            []
        )

        for resource in resources:

            st.write(
                f"📘 {resource}"
            )

    else:

        st.warning(
            "Please enter both skills and interests."
        )