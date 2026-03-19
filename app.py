from flask import Flask, request, render_template_string
import random

app = Flask(__name__)

hacks_info = {
    "Active Recall": {
        "desc": "Test yourself instead of only rereading.",
        "use_case": "Best if you forget fast and want stronger memory.",
        "citation": "Practice testing is one of the strongest study techniques."
    },
    "Spaced Repetition": {
        "desc": "Review material across multiple days instead of cramming once.",
        "use_case": "Best if you forget quickly or study for exams over time.",
        "citation": "Distributed practice improves long-term retention."
    },
    "Pomodoro Technique": {
        "desc": "Study in short focused sessions, like 25 minutes work + 5 minutes break.",
        "use_case": "Best if you procrastinate or lose focus.",
        "citation": "Useful for attention and avoiding burnout."
    },
    "Deep Work": {
        "desc": "Remove distractions and focus on one task only.",
        "use_case": "Best if your phone or noise keeps stealing your attention.",
        "citation": "Reducing distractions supports concentration."
    },
    "Feynman Technique": {
        "desc": "Explain the lesson in simple words as if teaching someone else.",
        "use_case": "Best if you want deep understanding, not just memorization.",
        "citation": "Self-explanation is a useful learning strategy."
    },
    "Interleaving": {
        "desc": "Mix different topics or problem types during study.",
        "use_case": "Best if you study many related subjects.",
        "citation": "Interleaved practice can improve flexible learning."
    }
}

questions = [
    {
        "id": "q1",
        "text": "Do you often get distracted by your phone or noise? 📱",
        "options": ["Yes", "No"]
    },
    {
        "id": "q2",
        "text": "Do you forget material quickly after studying? 🧠",
        "options": ["Yes", "No"]
    },
    {
        "id": "q3",
        "text": "Do you study last minute like an action movie ending? 🎬",
        "options": ["Yes", "No"]
    },
    {
        "id": "q4",
        "text": "Would you rather test yourself or reread notes?",
        "options": ["Test", "Reread"]
    },
    {
        "id": "q5",
        "text": "Do you like explaining things to friends, walls, or imaginary students? 😂",
        "options": ["Yes", "No"]
    },
    {
        "id": "q6",
        "text": "Do you study many related topics and mix them together?",
        "options": ["Yes", "No"]
    }
]

weights = {
    "q1": {
        "Yes": {"Deep Work": 3, "Pomodoro Technique": 1},
        "No": {"Active Recall": 1}
    },
    "q2": {
        "Yes": {"Active Recall": 3, "Spaced Repetition": 3},
        "No": {"Feynman Technique": 1}
    },
    "q3": {
        "Yes": {"Pomodoro Technique": 2, "Spaced Repetition": 1},
        "No": {"Spaced Repetition": 2}
    },
    "q4": {
        "Test": {"Active Recall": 3},
        "Reread": {"Feynman Technique": 1}
    },
    "q5": {
        "Yes": {"Feynman Technique": 3},
        "No": {"Deep Work": 1}
    },
    "q6": {
        "Yes": {"Interleaving": 3},
        "No": {"Spaced Repetition": 1}
    }
}

funny_fake_hacks = [
    "Highlighting literally everything until the page becomes a rainbow 🌈",
    "Studying with 47 tabs open and calling it multitasking 😭",
    "Watching one productivity reel and feeling academically reborn 😎"
]

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Study Hack Advisor</title>
    <style>
       body {
    font-family: Arial, sans-serif;
    max-width: 900px;
    margin: 40px auto;
    padding: 20px;
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: #111;
}

.card {
    background: white;
    padding: 20px;
    margin-bottom: 20px;
    border-radius: 16px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.15);
    transition: transform 0.2s ease;
}

.card:hover {
    transform: scale(1.02);
}
        h1, h2 {
            color: #222;
        }
        .card {
            background: white;
            padding: 18px;
            margin-bottom: 18px;
            border-radius: 12px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        }
        .btn {
            background: #2563eb;
            color: white;
            border: none;
            padding: 12px 18px;
            border-radius: 10px;
            cursor: pointer;
            font-size: 16px;
        }
        .btn:hover {
            background: #1d4ed8;
        }
        label {
            display: block;
            margin: 8px 0;
        }
        .result {
            background: #ecfeff;
            border-left: 5px solid #06b6d4;
            padding: 12px;
            margin: 10px 0;
            border-radius: 8px;
        }
    </style>
</head>
<body>
    <h1>🎓 Do Study Hacks Actually Work?</h1>
   <p>
This interactive tool evaluates your study habits and recommends techniques supported by learning science,
particularly active recall and spaced repetition, which research identifies as highly effective strategies.
</p>

    {% if results %}
        <h2>🎯 Your Top 3 Study Hacks</h2>
        {% for hack in results %}
            <div class="result">
                <h3>{{ hack.name }} (score: {{ hack.score }})</h3>
                <p><strong>What it is:</strong> {{ hack.desc }}</p>
                <p><strong>Best for:</strong> {{ hack.use_case }}</p>
                <p><strong>Research note:</strong> {{ hack.citation }}</p>
                <div class="card">
    <h3>🧠 Final Insight</h3>
    <p>
    Not all study hacks on social media are effective. While many viral techniques are appealing,
    only a few—such as active recall and spaced repetition—are strongly supported by research.
    </p>
</div>
            </div>
        {% endfor %}

        <div class="card">
            <h3>😂 Bonus fake hack</h3>
            <p>{{ joke }}</p>
        </div>

        <div class="card">
            <h3>📚 Scholarly note</h3>
            <p>This tool is inspired by research showing that practice testing (active recall) and distributed practice (spaced repetition) are among the strongest study techniques.</p>
        </div>

        <a href="/"><button class="btn">Try Again</button></a>

    {% else %}
        <form method="POST">
            {% for q in questions %}
                <div class="card">
                    <p><strong>{{ q.text }}</strong></p>
                    {% for option in q.options %}
                        <label>
                            <input type="radio" name="{{ q.id }}" value="{{ option }}" required>
                            {{ option }}
                        </label>
                    {% endfor %}
                </div>
            {% endfor %}
            <button class="btn" type="submit">Get My Study Hacks</button>
        </form>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        scores = {hack: 0 for hack in hacks_info}

        for q in questions:
            answer = request.form.get(q["id"])
            if answer in weights[q["id"]]:
                for hack, points in weights[q["id"]][answer].items():
                    scores[hack] += points

        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:3]

        results = []
        for name, score in ranked:
            info = hacks_info[name]
            results.append({
                "name": name,
                "score": score,
                "desc": info["desc"],
                "use_case": info["use_case"],
                "citation": info["citation"]
            })

        return render_template_string(
            HTML,
            results=results,
            joke=random.choice(funny_fake_hacks)
        )

    return render_template_string(HTML, questions=questions, results=None)

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)