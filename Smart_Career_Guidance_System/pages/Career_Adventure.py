import streamlit as st

st.set_page_config(
    page_title="Career Adventure Mode",
    page_icon="🎮"
)

st.title("🎮 Career Adventure Mode")

st.markdown("""
Welcome Explorer! 🚀

Answer the questions below honestly.

At the end of the journey, you'll discover the career path that best matches your personality and interests.
""")

score = {
    "Data Scientist": 0,
    "AI Engineer": 0,
    "Software Engineer": 0,
    "Cybersecurity Analyst": 0,
    "UI UX Designer": 0,
    "Digital Marketer": 0
}

# ---------------- QUESTIONS ----------------

q1 = st.radio(
    "1️⃣ Which activity sounds most exciting?",
    [
        "Analyzing data",
        "Building intelligent systems",
        "Developing software",
        "Protecting systems",
        "Designing interfaces",
        "Promoting products"
    ]
)

q2 = st.radio(
    "2️⃣ What would you rather learn?",
    [
        "Statistics",
        "Machine Learning",
        "Programming",
        "Ethical Hacking",
        "Figma",
        "Social Media Marketing"
    ]
)

q3 = st.radio(
    "3️⃣ What type of problem do you enjoy solving?",
    [
        "Data problems",
        "AI problems",
        "Coding problems",
        "Security threats",
        "User experience issues",
        "Marketing challenges"
    ]
)

q4 = st.radio(
    "4️⃣ What would be your dream project?",
    [
        "Predicting future trends",
        "Creating an AI chatbot",
        "Building an app",
        "Finding security flaws",
        "Designing a mobile app interface",
        "Launching a brand campaign"
    ]
)

q5 = st.radio(
    "5️⃣ Which YouTube content interests you most?",
    [
        "Data Science",
        "Artificial Intelligence",
        "Programming",
        "Cyber Security",
        "UI/UX Design",
        "Digital Marketing"
    ]
)

q6 = st.radio(
    "6️⃣ Which skill would you love to master?",
    [
        "Data Analysis",
        "Deep Learning",
        "Software Development",
        "Penetration Testing",
        "User Experience Design",
        "SEO"
    ]
)

q7 = st.radio(
    "7️⃣ Which school subject do you enjoy the most?",
    [
        "Mathematics",
        "Computer Science",
        "Programming",
        "Networking",
        "Art & Design",
        "Business Studies"
    ]
)

q8 = st.radio(
    "8️⃣ What motivates you most?",
    [
        "Finding insights",
        "Building smart machines",
        "Creating software",
        "Protecting people",
        "Creating beautiful designs",
        "Growing businesses"
    ]
)

q9 = st.radio(
    "9️⃣ Which work environment sounds best?",
    [
        "Research Lab",
        "AI Company",
        "Software Company",
        "Security Operations Center",
        "Design Studio",
        "Marketing Agency"
    ]
)

q10 = st.radio(
    "🔟 Which title sounds coolest?",
    [
        "Data Scientist",
        "AI Engineer",
        "Software Engineer",
        "Cybersecurity Analyst",
        "UI UX Designer",
        "Digital Marketer"
    ]
)

if st.button("🚀 Reveal My Career Path"):

    answers = [
        q1, q2, q3, q4, q5,
        q6, q7, q8, q9, q10
    ]

    mapping = {
        "Analyzing data": "Data Scientist",
        "Statistics": "Data Scientist",
        "Data problems": "Data Scientist",
        "Predicting future trends": "Data Scientist",
        "Data Science": "Data Scientist",
        "Data Analysis": "Data Scientist",
        "Mathematics": "Data Scientist",
        "Finding insights": "Data Scientist",
        "Research Lab": "Data Scientist",

        "Building intelligent systems": "AI Engineer",
        "Machine Learning": "AI Engineer",
        "AI problems": "AI Engineer",
        "Creating an AI chatbot": "AI Engineer",
        "Artificial Intelligence": "AI Engineer",
        "Deep Learning": "AI Engineer",
        "Building smart machines": "AI Engineer",
        "AI Company": "AI Engineer",

        "Developing software": "Software Engineer",
        "Programming": "Software Engineer",
        "Coding problems": "Software Engineer",
        "Building an app": "Software Engineer",
        "Software Development": "Software Engineer",
        "Creating software": "Software Engineer",
        "Software Company": "Software Engineer",

        "Protecting systems": "Cybersecurity Analyst",
        "Ethical Hacking": "Cybersecurity Analyst",
        "Security threats": "Cybersecurity Analyst",
        "Finding security flaws": "Cybersecurity Analyst",
        "Cyber Security": "Cybersecurity Analyst",
        "Penetration Testing": "Cybersecurity Analyst",
        "Networking": "Cybersecurity Analyst",
        "Protecting people": "Cybersecurity Analyst",
        "Security Operations Center": "Cybersecurity Analyst",

        "Designing interfaces": "UI UX Designer",
        "Figma": "UI UX Designer",
        "User experience issues": "UI UX Designer",
        "Designing a mobile app interface": "UI UX Designer",
        "UI/UX Design": "UI UX Designer",
        "User Experience Design": "UI UX Designer",
        "Art & Design": "UI UX Designer",
        "Creating beautiful designs": "UI UX Designer",
        "Design Studio": "UI UX Designer",

        "Promoting products": "Digital Marketer",
        "Social Media Marketing": "Digital Marketer",
        "Marketing challenges": "Digital Marketer",
        "Launching a brand campaign": "Digital Marketer",
        "Digital Marketing": "Digital Marketer",
        "SEO": "Digital Marketer",
        "Business Studies": "Digital Marketer",
        "Growing businesses": "Digital Marketer",
        "Marketing Agency": "Digital Marketer",

        "Data Scientist": "Data Scientist",
        "AI Engineer": "AI Engineer",
        "Software Engineer": "Software Engineer",
        "Cybersecurity Analyst": "Cybersecurity Analyst",
        "UI UX Designer": "UI UX Designer",
        "Digital Marketer": "Digital Marketer"
    }

    for answer in answers:
        career = mapping.get(answer)
        if career:
            score[career] += 1

    sorted_scores = sorted(
        score.items(),
        key=lambda x: x[1],
        reverse=True
    )

    total_points = sum(score.values())

    st.success("🎉 Assessment Complete!")

    st.subheader("🏆 Top Career Matches")

    for career, points in sorted_scores[:3]:
        percentage = round((points / total_points) * 100, 1)
        st.write(f"**{career}** — {percentage}% Match")

    best_career = sorted_scores[0][0]

    st.subheader("🧠 Personality Summary")

    summaries = {
        "Data Scientist":
        "You enjoy analytics, discovering patterns and making data-driven decisions.",

        "AI Engineer":
        "You love intelligent systems, automation and futuristic technologies.",

        "Software Engineer":
        "You enjoy building applications and solving coding challenges.",

        "Cybersecurity Analyst":
        "You enjoy protecting systems and identifying security threats.",

        "UI UX Designer":
        "You are creative and enjoy improving user experiences.",

        "Digital Marketer":
        "You enjoy understanding audiences and growing brands."
    }

    st.info(summaries.get(best_career, ""))

    st.balloons()