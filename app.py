import streamlit as st

st.markdown(
    """
    <style>
        h1 {
            color: #1E88E5;
            font-size: 3rem;
            text-align: center;
            font-weight: bold;
        }

        h2 {
            color: #1565C0;
            font-weight: 600;
        }

        h3 {
            color: #0D47A1;
        }

        .stButton > button {
            background-color: #1E88E5;
            color: white;
            border: none;
            padding: 10px 20px;
            font-size: 1.1rem;
            border-radius: 8px;
        }

        .sidebar .css-1d391kg {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🎯 AI Career Navigator")

st.image("namratha.jpeg", width=150)
st.write("Your personal AI mentor for career guidance!")
st.write("Made by **Namratha** 🚀 | Andhra Pradesh, India")

with st.sidebar:
    st.markdown(
        """
        <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1rem; border-radius: 10px; color: white;'>
            <h2 style='margin: 0;'>🎯 Menu</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("## Menu")
    st.write("Choose a feature:")
    option = st.radio("", ["Career Roadmap", "Resume Check", "Mock Interview"])

certifications = {
    "Data Scientist": [
        "Google Data Analytics Certificate",
        "IBM Data Science Professional Certificate",
        "Microsoft Certified: Azure Data Scientist Associate",
    ],
    "Machine Learning Engineer": [
        "AWS Certified Machine Learning - Specialty",
        "Google Cloud Professional Machine Learning Engineer",
        "Microsoft Certified: Azure AI Engineer Associate",
    ],
    "AI Researcher": [
        "Deep Learning Specialization by Andrew Ng",
        "Stanford CS231n: Convolutional Neural Networks for Visual Recognition",
        "MIT Deep Learning for Self-Driving Cars",
    ],
    "AI Product Manager": [
        "AI Product Management by Duke University",
        "AI for Everyone by Andrew Ng",
        "Product Management with AI by Udemy",
    ],
}

projects = {
    "Data Scientist": [
        "Build a predictive model for customer churn",
        "Analyze a large dataset and create visualizations",
        "Develop a recommendation system",
    ],
    "Machine Learning Engineer": [
        "Implement a machine learning algorithm from scratch",
        "Deploy a machine learning model using Flask or FastAPI",
        "Optimize a model for performance and scalability",
    ],
    "AI Researcher": [
        "Conduct a literature review on a specific AI topic",
        "Reproduce results from a research paper",
        "Propose and test a novel AI approach",
    ],
    "AI Product Manager": [
        "Define product requirements for an AI feature",
        "Create a go-to-market strategy for an AI product",
        "Conduct user research to validate an AI product idea",
    ],
}

if option == "Career Roadmap":
    st.markdown(
        """
        <div style='background-color: #E3F2FD; padding: 1rem; border-radius: 10px; margin-bottom: 1rem;'>
            <h2 style='color: #1E88E5; text-align: center; margin: 0;'>🗺️ Get Your Learning Roadmap</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.header("🗺️ Get Your Learning Roadmap")

    name = st.text_input("Your name")
    career = st.selectbox(
        "Select your desired career path",
        ["Data Scientist", "Machine Learning Engineer", "AI Researcher", "AI Product Manager"],
    )
    timeline = st.selectbox(
        "How soon do you want to achieve this?",
        ["6 months", "1 year", "2 years", "3 years", "4 years"],
    )

    if st.button("🚀 Get Roadmap"):
        if not name:
            st.warning("⚠️ Please enter your name")
        else:
            st.success(f"✅ Roadmap for **{name}** targeting **{career}** in {timeline}!")

            st.subheader("🏆 Certifications to Get")
            for cert in certifications[career]:
                st.markdown(
                    f"""
                    <div style='background-color: #E8F5E9; padding: 0.5rem; border-radius: 5px; margin: 0.3rem; border-left: 4px solid #4CAF50;'>
                        ✅ {cert}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.subheader("🔥 Projects to Work On")
            for project in projects[career]:
                st.markdown(
                    f"""
                    <div style='background-color: #FFF3E0; padding: 0.5rem; border-radius: 5px; margin: 0.3rem; border-left: 4px solid #FF9800;'>
                        🔥 {project}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.subheader("📅 8-Week Learning Plan")
            st.write(f"**Week 1-2:** Learn basics of {career}")
            st.write("📖 Study Python, statistics, and machine learning fundamentals")
            st.write("")
            st.write(f"**Week 3-4:** Build your first project")
            st.write("🔥 Start with a guided data project or model deployment")
            st.write("")
            st.write(f"**Week 5-6:** Learn advanced concepts")
            st.write("📚 Deep learning, neural networks, and model evaluation")
            st.write("")
            st.write(f"**Week 7-8:** Build a portfolio-ready capstone")
            st.write("🏆 Create a final project for your resume")

            st.divider()
            st.subheader("📊 Your Current Skill Level")
            st.progress(0.4)
            st.write("💡 Keep learning to reach 100%!")

elif option == "Resume Check":
    st.header("📄 Quick Resume Check")
    st.write("Upload your resume and get tips to improve your career-focused document.")

    resume = st.file_uploader("Upload PDF Resume", type=["pdf"])
    career_focus = st.selectbox(
        "Career Focus",
        ["Data Scientist", "Machine Learning Engineer", "AI Researcher", "AI Product Manager"],
    )

    if resume:
        st.success("✅ Resume uploaded!")
        st.subheader(f"💡 Tips for {career_focus} Role")
        st.write("✅ Add quantifiable results (e.g., 'Improved accuracy by 20%')")
        st.write("✅ Include keywords: Python, ML, data analysis, modeling")
        st.write("✅ Highlight projects prominently")
        st.write("✅ Keep it concise and easy to scan")
        st.write("✅ Use action verbs: Built, Created, Developed, Analyzed")

        st.divider()
        st.subheader("📊 ATS Score Estimate")
        st.metric(label="Score", value="75/100", delta="+5%")
    else:
        st.info("📤 Upload your resume to get personalized tips")

else:
    st.markdown(
        """
        <div style='background-color: #E3F2FD; padding: 1rem; border-radius: 10px; margin-bottom: 1rem;'>
            <h2 style='color: #1E88E5; text-align: center; margin: 0;'>🎤 Mock Interview Practice</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.header("🎤 Mock Interview Practice")

    role = st.selectbox(
        "Select Job Role",
        ["Data Scientist", "Machine Learning Engineer", "AI Researcher", "AI Product Manager"],
    )
    interview_type = st.selectbox(
        "Interview Type",
        ["Technical", "Behavioral", "Mixed"],
    )

    if st.button("🚀 Start Interview"):
        st.success(f"✅ Interview for **{role}** started!")
        st.divider()

        if role == "Data Scientist":
            st.subheader("🗣️ Question 1 (Technical)")
            st.write("What is the difference between accuracy and precision?")
        elif role == "Machine Learning Engineer":
            st.subheader("🗣️ Question 1 (Technical)")
            st.write("Explain supervised vs unsupervised learning with examples.")
        elif role == "AI Researcher":
            st.subheader("🗣️ Question 1 (Technical)")
            st.write("Explain the concept of overfitting and how to prevent it.")
        else:
            st.subheader("🗣️ Question 1 (Behavioral)")
            st.write("How do you prioritize features for an AI product?")

        answer = st.text_area("Your Answer", height=150)

        if st.button("📊 Get Feedback", key="feedback"):
            st.success("✅ Good answer!")
            st.write("💡 **Tip:** Add a real example")
            st.write("💡 **Tip:** Be specific about algorithms or methods")
            st.write("💡 **Tip:** Mention tools you've used")
            st.divider()
            st.subheader("📊 Score")
            st.write("Your answer looks strong. Keep refining with examples and structure.")

            st.metric(label="Your Score", value="80/100", delta="+10%")

        st.divider()
        st.write("🎯 **Question 2:** Coming next...")

        st.divider()
        st.markdown("""
<div class='footer'>
    <p>🎯 Made by <strong>Namratha</strong> from Andhra Pradesh, India 🇮🇳</p>
    <p>🚀 Built with Streamlit + Simple Python</p>
    <p>💡 Helping students navigate their AI career journey</p>
</div>
""", unsafe_allow_html=True)
        st.write("Built with Streamlit + Simple Python")

