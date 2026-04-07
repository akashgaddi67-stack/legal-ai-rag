from flask import Flask, request, jsonify, render_template
from rag import load_pdf, retrieve_relevant
from agents.summarizer import summarizer_agent
from agents.risk_detector import risk_agent

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]
    file.save("temp.pdf")

    load_pdf("temp.pdf")

    return jsonify({"message": "PDF uploaded successfully"})

def validate_response(response, context):
    words = response.lower().split()
    matches = sum(1 for w in words if w in context.lower())

    if matches < 5:
        return "⚠️ Answer may not be fully supported by document."

    return response

@app.route("/ask", methods=["POST"])
def ask():
    query = request.json["query"]

    context = retrieve_relevant(query)

    if context.strip() == "":
        return jsonify({
            "summary": "No document uploaded.",
            "risk": "-"
        })

    full_input = f"""
Use ONLY this content:

{context}

Question:
{query}

If answer not found, say "Not found in document."
"""

    summary = summarizer_agent(full_input)
    risk = risk_agent(full_input)

    summary = validate_response(summary, context)
    risk = validate_response(risk, context)

    return jsonify({
        "summary": summary,
        "risk": risk
    })

if __name__ == "__main__":
    app.run(debug=True)