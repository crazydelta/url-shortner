from flask import Flask, request, jsonify, redirect
from utils import generate_short_code, is_valid_url
from models import URLStore

app = Flask(__name__)
store = URLStore()


@app.route("/", methods=["GET"])
def home():
    return "URL Shortener Service"


@app.route("/api/shorten", methods=["POST"])
def shorten():
    data = request.get_json(force=True, silent=True)
    if not data or 'url' not in data or not is_valid_url(data['url']):
        return jsonify({"error": "Invalid input"}), 400

    code = generate_short_code()
    while store.get(code):  # avoid duplicates
        code = generate_short_code()

    store.add(code, data['url'])
    return jsonify({"short_code": code}), 201


@app.route("/<short_code>", methods=["GET"])
def redirect_url(short_code):
    entry = store.get(short_code)
    if not entry:
        return jsonify({"error": "Short code not found"}), 404

    store.increment_clicks(short_code)
    return redirect(entry["url"])


@app.route("/api/stats/<short_code>", methods=["GET"])
def stats(short_code):
    data = store.stats(short_code)
    if not data:
        return jsonify({"error": "Short code not found"}), 404

    return jsonify({
        "url": data["url"],
        "created_at": data["created_at"],
        "clicks": data["clicks"]
    }), 200


if __name__ == '__main__':
    app.run(debug=True, port=5001)