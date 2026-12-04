from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/create-profile", methods=["POST"])
def create_profile():
    data = request.get_json(silent=True) or {}

    name = data.get("name", "").strip()
    bio = data.get("bio", "").strip()
    image_url = data.get("image_url", "").strip()

    if not name or not bio or not image_url:
        return jsonify({"error": "Please fill in all three fields."}), 400

    return jsonify({
        "name": name,
        "bio": bio,
        "image_url": image_url
    })


if __name__ == "__main__":
    app.run(debug=True)