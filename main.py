from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "success",
        "message": "My AI Video Studio API is running!"
    })

@app.route("/health")
def health():
    return jsonify({"status": "online"})

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}

    prompt = data.get("prompt", "")

    if not prompt:
        return jsonify({
            "status": "error",
            "message": "Prompt is required"
        }), 400

    return jsonify({
        "status": "success",
        "message": "Prompt received successfully",
        "prompt": prompt
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
