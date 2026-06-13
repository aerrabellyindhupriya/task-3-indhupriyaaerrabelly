# ==========================================
# AI Career & Learning Roadmap Recommender
# DecodeLabs Project 3
# ==========================================

print("=" * 60)
print(" AI CAREER & LEARNING ROADMAP RECOMMENDER ")
print("=" * 60)

name = input("\nEnter Your Name: ")
age = int(input("Enter Your Age: "))

print("\nChoose Your Skill Level")
print("1. Beginner")
print("2. Intermediate")
print("3. Advanced")
skill_level = input("Enter choice (1-3): ")

print("\nAvailable Interests:")
print("AI, Coding, Technology, Data Science, Security")
print("Design, Creativity, Business, Marketing, Analytics")

interests_input = input(
    "\nEnter your interests separated by commas: "
).lower()

user_interests = [x.strip() for x in interests_input.split(",")]

print("\nWhat describes you best?")
print("1. Problem Solver")
print("2. Creative Thinker")
print("3. Data Lover")
print("4. Team Leader")

personality = input("Choose (1-4): ")

print("\nPreferred Learning Style")
print("1. Practical")
print("2. Theory")
print("3. Mixed")

learning_style = input("Choose (1-3): ")

# ------------------------------------------
# Career Database
# ------------------------------------------

careers = {
    "Machine Learning Engineer": {
        "interests": ["ai", "coding", "technology", "data science"],
        "skills": [
            "Python",
            "Machine Learning",
            "Statistics",
            "Deep Learning"
        ],
        "projects": [
            "Chatbot",
            "Flower Classification",
            "Recommendation System",
            "Resume Analyzer"
        ],
        "certifications": [
            "AI Fundamentals",
            "Machine Learning Basics",
            "Python for AI"
        ],
        "roadmap": [
            "Month 1: Python",
            "Month 2: Data Analysis",
            "Month 3: Machine Learning",
            "Month 4: Deep Learning",
            "Month 5: Projects",
            "Month 6: Portfolio Building"
        ]
    },

    "Data Scientist": {
        "interests": ["data science", "analytics", "ai", "technology"],
        "skills": [
            "Python",
            "Statistics",
            "Data Visualization",
            "SQL"
        ],
        "projects": [
            "Sales Dashboard",
            "Data Analysis",
            "Prediction Model",
            "Customer Analytics"
        ],
        "certifications": [
            "Data Science Foundations",
            "Python Analytics",
            "SQL Basics"
        ],
        "roadmap": [
            "Month 1: Python",
            "Month 2: Statistics",
            "Month 3: SQL",
            "Month 4: Visualization",
            "Month 5: Projects",
            "Month 6: Portfolio"
        ]
    },

    "Software Developer": {
        "interests": ["coding", "technology", "development"],
        "skills": [
            "Python",
            "Git",
            "Web Development",
            "Problem Solving"
        ],
        "projects": [
            "Calculator",
            "Portfolio Website",
            "Task Manager",
            "API Project"
        ],
        "certifications": [
            "Python Programming",
            "Git & GitHub",
            "Web Development"
        ],
        "roadmap": [
            "Month 1: Python",
            "Month 2: Git",
            "Month 3: HTML/CSS",
            "Month 4: JavaScript",
            "Month 5: Projects",
            "Month 6: Portfolio"
        ]
    },

    "Cyber Security Analyst": {
        "interests": ["security", "technology", "coding"],
        "skills": [
            "Networking",
            "Linux",
            "Ethical Hacking",
            "Security Analysis"
        ],
        "projects": [
            "Password Checker",
            "Network Scanner",
            "Log Analyzer",
            "Security Audit"
        ],
        "certifications": [
            "Cyber Security Basics",
            "Network Security",
            "Linux Essentials"
        ],
        "roadmap": [
            "Month 1: Networking",
            "Month 2: Linux",
            "Month 3: Security Basics",
            "Month 4: Ethical Hacking",
            "Month 5: Projects",
            "Month 6: Portfolio"
        ]
    },

    "UI/UX Designer": {
        "interests": ["design", "creativity"],
        "skills": [
            "Figma",
            "Wireframing",
            "User Research",
            "Prototyping"
        ],
        "projects": [
            "Mobile App Design",
            "Website Redesign",
            "Dashboard Design",
            "Portfolio UI"
        ],
        "certifications": [
            "UI Fundamentals",
            "UX Research",
            "Figma Mastery"
        ],
        "roadmap": [
            "Month 1: Design Basics",
            "Month 2: Figma",
            "Month 3: UX Research",
            "Month 4: Prototyping",
            "Month 5: Projects",
            "Month 6: Portfolio"
        ]
    }
}

# ------------------------------------------
# Recommendation Logic
# ------------------------------------------

scores = {}

for career, data in careers.items():

    score = 0

    for interest in user_interests:
        if interest in data["interests"]:
            score += 20

    if personality == "1":
        if career in [
            "Machine Learning Engineer",
            "Software Developer",
            "Cyber Security Analyst"
        ]:
            score += 10

    elif personality == "2":
        if career == "UI/UX Designer":
            score += 15

    elif personality == "3":
        if career == "Data Scientist":
            score += 15

    elif personality == "4":
        if career == "Software Developer":
            score += 10

    scores[career] = score

sorted_careers = sorted(
    scores.items(),
    key=lambda x: x[1],
    reverse=True
)

# ------------------------------------------
# Display Results
# ------------------------------------------

print("\n" + "=" * 60)
print("PERSONALIZED CAREER RECOMMENDATIONS")
print("=" * 60)

for i, (career, score) in enumerate(sorted_careers[:3], start=1):
    print(f"\n{i}. {career}")
    print(f"Career Match Score: {score}%")

best_career = sorted_careers[0][0]

print("\n" + "=" * 60)
print("BEST MATCH")
print("=" * 60)

print(f"\n{name}, your recommended career is:")
print(f"\n>>> {best_career}")

print("\nRecommended Skills:")

for skill in careers[best_career]["skills"]:
    print("-", skill)

print("\nSuggested Projects:")

for project in careers[best_career]["projects"]:
    print("-", project)

print("\nRecommended Certifications:")

for cert in careers[best_career]["certifications"]:
    print("-", cert)

print("\n6-Month Learning Roadmap:")

for step in careers[best_career]["roadmap"]:
    print(step)

print("\nStrength Analysis")

if "ai" in user_interests:
    print("✔ Strong Interest in AI")

if "coding" in user_interests:
    print("✔ Technical Mindset")

if "data science" in user_interests:
    print("✔ Analytical Thinking")

if "design" in user_interests:
    print("✔ Creative Thinking")

print("\nAchievement Badge")

if best_career == "Machine Learning Engineer":
    print("🤖 Future ML Engineer Badge")

elif best_career == "Data Scientist":
    print("📊 Data Explorer Badge")

elif best_career == "Software Developer":
    print("💻 Coding Champion Badge")

elif best_career == "Cyber Security Analyst":
    print("🔐 Cyber Defender Badge")

else:
    print("🎨 Creative Designer Badge")

# ------------------------------------------
# Save Report
# ------------------------------------------

report = f"""
==========================================
AI CAREER RECOMMENDATION REPORT
==========================================

Name: {name}
Age: {age}

Best Career Match:
{best_career}

Top Recommendations:
{sorted_careers[:3]}
"""

with open("career_report.txt", "w", encoding="utf-8") as file:
    file.write(report)

print("\nReport Saved Successfully!")
print("File Name: career_report.txt")

print("\nThank you for using the AI Career Recommender!")