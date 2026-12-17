from flask import Flask, render_template, request, jsonify
import re
from urllib.parse import parse_qs, urlparse

app = Flask(__name__)

MAX_BIO_LENGTH = 300


def normalize_image_url(image_url):
    parsed_url = urlparse(image_url)
    host = parsed_url.netloc.lower()

    if host.endswith("drive.google.com"):
        match = re.search(r"/(?:file/d/|d/)([^/]+)", parsed_url.path)
        if match:
            file_id = match.group(1)
        else:
            file_id = parse_qs(parsed_url.query).get("id", [None])[0]

        if file_id:
            return f"https://drive.google.com/uc?export=view&id={file_id}"

    return image_url


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/profile", methods=["POST"])
def create_profile():
    # This endpoint expects JSON sent by fetch().
    if not request.is_json:
        return jsonify({"error": "Request must contain JSON data."}), 400

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON body."}), 400

    name = data.get("name", "")
    bio = data.get("bio", "")
    image_url = data.get("imageUrl", "")

    # Make sure all values are strings before validating them.
    if not all(isinstance(value, str) for value in (name, bio, image_url)):
        return jsonify({"error": "Name, bio, and image URL must be text."}), 400

    name = name.strip()
    bio = bio.strip()
    image_url = image_url.strip()

    if not name:
        return jsonify({"error": "Please enter your name."}), 400

    if not bio:
        return jsonify({"error": "Please enter a bio."}), 400

    if len(bio) > MAX_BIO_LENGTH:
        return jsonify({
            "error": f"Bio must be {MAX_BIO_LENGTH} characters or fewer."
        }), 400

    parsed_url = urlparse(image_url)
    if (
        not image_url.startswith("https://")
        or parsed_url.scheme != "https"
        or not parsed_url.netloc
    ):
        return jsonify({
            "error": "Image URL must be a valid URL that starts with https://."
        }), 400

    if parsed_url.hostname in {"google.com", "www.google.com"} and parsed_url.path == "/search":
        return jsonify({
            "error": "Google search links are not image files. Use a direct image address or a Google Drive share link."
        }), 400

    image_url = normalize_image_url(image_url)

    # Return cleaned values. The browser builds the card from this response.
    return jsonify({
        "name": name,
        "bio": bio,
        "imageUrl": image_url
    }), 200


if __name__ == "__main__":
    app.run(debug=True)
