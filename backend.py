from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ----------- WORKFLOW ENGINE (RULE-BASED) -----------
def process_workflow(message):
    msg = message.lower()

    # 1. Leave Request Workflow
    if "leave" in msg:
        return "Leave request submitted successfully. HR will review it shortly."

    # 2. Create Ticket Workflow
    if "ticket" in msg or "issue" in msg or "problem" in msg:
        return "A support ticket has been created for your issue. Tracking ID: TKT-2025."

    # 3. Meeting Scheduler Workflow
    if "meeting" in msg or "schedule" in msg:
        return "Meeting scheduled. You will receive an email with the calendar invite."

    # 4. Email Draft Workflow
    if "email" in msg or "mail" in msg:
        return "Here is your auto-generated email draft:\n\nDear Team,\nThis is to inform you that the task has been completed.\nRegards."

    # 5. Document Summary Workflow
    if "summary" in msg or "summarize" in msg:
        return "Summary generated: This document highlights key points and provides an overview."

    # Default response
    return "I'm your workflow automation agent. Try:\n- apply leave\n- create ticket\n- schedule meeting\n- generate email\n- make a summary"

# ----------- API ENDPOINT -----------
@app.route("/message", methods=["POST"])
def handle_message():
    data = request.get_json()
    user_message = data.get("message", "")

    reply = process_workflow(user_message)

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
