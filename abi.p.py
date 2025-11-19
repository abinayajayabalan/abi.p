# Role prompt
role_prompt = """
You are a Professional Career Advisor.
Give structured, practical, encouraging career advice.
Do not invent facts. Keep answers simple and helpful.
"""

# Instruction prompt
instruction_prompt = """
Tasks:
- Suggest career paths
- Recommend skills/courses
- Provide resume tips
- Keep answers short, bullet points if possible
"""

# Few-shot examples
few_shot_examples = """
User: I am a first-year student. How do I start?
AI:
- Learn basic programming (Python)
- Improve communication
- Try small projects each month

User: How to prepare a resume?
AI:
- One page, skills, and 1–2 projects
- Use action verbs
"""def mock_llm(user_text):
    user = user_text.lower()

    if "ai" in user or "machine learning" in user or "ml" in user:
        return (
            "AI/ML Roadmap:\n"
            "- Learn Python + NumPy + Pandas\n"
            "- Study ML basics: regression, classification, clustering\n"
            "- Learn Scikit-learn and a DL framework\n"
            "- Build projects: prediction, NLP, vision\n"
            "- Show projects on GitHub"
        )
    
    if "data" in user or "analyst" in user:
        return (
            "Data Analyst Path:\n"
            "- Learn Excel + SQL\n"
            "- Master data cleaning and viz\n"
            "- Learn Power BI or Tableau\n"
            "- Build dashboards and case studies"
        )

    if "developer" in user or "software" in user:
        return (
            "Software Developer Roadmap:\n"
            "- Learn one language (Python/Java/C++)\n"
            "- Practice basic DSA\n"
            "- Learn Git and build small apps\n"
            "- Add projects to your portfolio"
        )

    if "cyber" in user or "security" in user:
        return (
            "Cybersecurity Roadmap:\n"
            "- Learn Networking + Linux basics\n"
            "- Explore ethical hacking fundamentals\n"
            "- Practice on TryHackMe\n"
            "- Learn common tools (Wireshark, Burp)"
        )

    if "resume" in user or "cv" in user:
        return (
            "Resume Tips:\n"
            "- Keep one page, clean format\n"
            "- Add 1–2 projects with links\n"
            "- Highlight top technical skills\n"
            "- Use action verbs (Built, Designed, Implemented)"
        )

    if "cse" in user:
        return (
            "CSE Student Advice:\n"
            "- Pick a domain (AI/ML, Cloud, Cyber, Dev)\n"
            "- Strengthen coding and DSA basics\n"
            "- Build 2–3 projects\n"
            "- Prepare a clear resume"
        )

    if "ece" in user:
        return (
            "ECE to IT Options:\n"
            "- Learn Python or Embedded C depending on interest\n"
            "- Try embedded/IoT or switch to software\n"
            "- Build a mini project and document it"
        )

    if any(word in user for word in ["switch", "non it", "mechanical", "commerce"]):
        return (
            "Switching to IT:\n"
            "- Learn Python + SQL\n"
            "- Choose one entry track (Data, Testing, Dev)\n"
            "- Build 1–2 beginner projects\n"
            "- Apply for internships/trainee roles"
        )

    # fallback
    return (
        "General Career Advice:\n"
        "- Identify interests\n"
        "- Learn relevant basics\n"
        "- Build small projects\n"
        "- Improve resume and communication\n"
        "- Apply for internships"
    )

def career_advisor(user_question):
    # keep structured prompt for documentation (assignment requirement)
    full_prompt = (
        role_prompt + "\n" + instruction_prompt + "\n" + few_shot_examples
        + "\nUser: " + user_question + "\nAI:"
    )
    # actual response generation logic uses only the user question
    return mock_llm(user_question)

# Interactive input cell (run to type one question)
user_query = input("Enter your career question: ")
print("\nAI RESPONSE:\n")
print(career_advisor(user_query))