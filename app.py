from flask import Flask, render_template, request

app = Flask(__name__)

def detect_prompt_smells(prompt):
    smells = []

    if len(prompt.split()) < 5:
        smells.append("Too vague")

    if "program" in prompt.lower() and not any(lang in prompt.lower() for lang in ["python", "java", "c++", "javascript"]):
        smells.append("Programming language not specified")

    if len(prompt.split()) > 60:
        smells.append("Over-complicated prompt")

    if "calculate" in prompt.lower() and "input" not in prompt.lower():
        smells.append("Missing input constraints")

    return smells


def prompt_quality_score(smells):
    if not smells:
        return "High"
    elif len(smells) <= 2:
        return "Medium"
    else:
        return "Low"


def improved_prompt(prompt, smells):
    improved = prompt

    if "Programming language not specified" in smells:
        improved += " (Use Python language)"

    if "Missing input constraints" in smells:
        improved += " with clear input parameters"

    if "Too vague" in smells:
        improved = "Please clearly specify the task, input, output, and format."

    return improved


@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        user_prompt = request.form["prompt"]
        smells = detect_prompt_smells(user_prompt)
        quality = prompt_quality_score(smells)
        improved = improved_prompt(user_prompt, smells)

        result = {
            "prompt": user_prompt,
            "smells": smells,
            "quality": quality,
            "improved": improved
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
