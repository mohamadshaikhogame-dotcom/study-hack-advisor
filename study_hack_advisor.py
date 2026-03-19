import random

# Study hacks database
hacks_info = {
    "Active Recall": {
        "desc": "Test yourself instead of only rereading.",
        "use_case": "Best if you forget fast and want stronger memory.",
        "citation": "Supported by learning research: practice testing is one of the most effective study techniques."
    },
    "Spaced Repetition": {
        "desc": "Review material across multiple days instead of cramming once.",
        "use_case": "Best if you forget quickly or study for exams over time.",
        "citation": "Supported by learning research: distributed practice improves long-term retention."
    },
    "Pomodoro Technique": {
        "desc": "Study in short focused sessions, like 25 minutes work + 5 minutes break.",
        "use_case": "Best if you procrastinate or lose focus.",
        "citation": "Useful for managing attention and avoiding burnout during study."
    },
    "Deep Work": {
        "desc": "Remove distractions and focus on one task only.",
        "use_case": "Best if your phone or noise keeps stealing your attention.",
        "citation": "Reducing distractions can improve concentration and memory performance."
    },
    "Feynman Technique": {
        "desc": "Explain the lesson in simple words as if teaching someone else.",
        "use_case": "Best if you want deep understanding, not just memorization.",
        "citation": "Self-explanation is supported in learning research as a useful strategy."
    },
    "Interleaving": {
        "desc": "Mix different topics or problem types during study.",
        "use_case": "Best if you study many related subjects.",
        "citation": "Interleaved practice can improve flexible learning and discrimination."
    }
}

questions = [
    {
        "question": "Do you often get distracted by your phone or noise? 📱",
        "options": {
            "Yes": {"Deep Work": 3, "Pomodoro Technique": 1},
            "No": {"Active Recall": 1}
        }
    },
    {
        "question": "Do you forget material quickly after studying? 🧠",
        "options": {
            "Yes": {"Active Recall": 3, "Spaced Repetition": 3},
            "No": {"Feynman Technique": 1}
        }
    },
    {
        "question": "Do you study last minute like an action movie ending? 🎬",
        "options": {
            "Yes": {"Pomodoro Technique": 2, "Spaced Repetition": 1},
            "No": {"Spaced Repetition": 2}
        }
    },
    {
        "question": "Would you rather test yourself or reread notes? (Test/Reread)",
        "options": {
            "Test": {"Active Recall": 3},
            "Reread": {"Feynman Technique": 1}
        }
    },
    {
        "question": "Do you like explaining things to friends, walls, or imaginary students? 😂",
        "options": {
            "Yes": {"Feynman Technique": 3},
            "No": {"Deep Work": 1}
        }
    },
    {
        "question": "Do you study many related topics and mix them together?",
        "options": {
            "Yes": {"Interleaving": 3},
            "No": {"Spaced Repetition": 1}
        }
    }
]

funny_fake_hacks = [
    "Highlighting literally everything until the page becomes a rainbow 🌈",
    "Studying with 47 tabs open and calling it multitasking 😭",
    "Watching one productivity reel and feeling academically reborn 😎"
]


def run_quiz():
    print("\n🎓 Welcome to the Study Hack Advisor!")
    print("Answer honestly. Your GPA is watching.\n")

    scores = {hack: 0 for hack in hacks_info}

    for i, q in enumerate(questions, start=1):
        print(f"Q{i}: {q['question']}")
        for option in q["options"]:
            print(f"  - {option}")

        answer = input("Your answer: ").strip().capitalize()
        print()

        if answer in q["options"]:
            for hack, points in q["options"][answer].items():
                scores[hack] += points
        else:
            print("Invalid answer entered, so I shall pretend you were mysterious and continue.\n")

    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top_3 = ranked[:3]

    print("🎯 Your Top 3 Study Hacks:\n")
    for name, score in top_3:
        info = hacks_info[name]
        print(f"{name} (score: {score})")
        print(f"   What it is: {info['desc']}")
        print(f"   Best for: {info['use_case']}")
        print(f"   Research note: {info['citation']}\n")

    print("😂 Bonus fake hack:")
    print(f"   {random.choice(funny_fake_hacks)}\n")

    print("📚 Scholarly note:")
    print("   This tool is inspired by research showing that practice testing (active recall)")
    print("   and distributed practice (spaced repetition) are among the strongest study techniques.")


if __name__ == "__main__":
    run_quiz()