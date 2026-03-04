from flask import Flask, request, jsonify
import subprocess

app = Flask(__name__)

@app.route("/")
def home():
    return "Server running"

@app.route("/process-demo", methods=["POST"])
def process_demo():
    data = request.json
    filepath = data.get("filepath")

    if not filepath:
        return jsonify({"error": "filepath missing"}), 400

    # Step 1: Extract demo data (creates v1 memo)
    result = subprocess.run(
        ["python", "scripts/extract_demo.py", filepath],
        capture_output=True,
        text=True
    )

    account_id = result.stdout.strip()

    if not account_id:
        return jsonify({"error": "Failed to extract account_id"}), 500

    # Step 2: Generate agent spec for v1
    subprocess.run(
        ["python", "scripts/generate_agent.py", account_id]
    )

    return jsonify({
        "status": "v1_created",
        "account_id": account_id
    })

@app.route("/process-onboarding", methods=["POST"])
def process_onboarding():
    data = request.json
    filepath = data.get("filepath")
    account_id = data.get("account_id")

    if not filepath or not account_id:
        return jsonify({"error": "filepath or account_id missing"}), 400

    result = subprocess.run(
        ["python", "scripts/extract_onboarding.py", filepath],
        capture_output=True,
        text=True
    )

    patch_json = result.stdout.strip()

    subprocess.run(
        ["python", "scripts/apply_patch.py", account_id, patch_json]
    )

    subprocess.run(
        ["python", "scripts/generate_agent.py", account_id]
    )

    return jsonify({
        "status": "v2_updated",
        "account_id": account_id
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)