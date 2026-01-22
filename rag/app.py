from flask import Flask, render_template, Response, request, jsonify
from nlp import get_similar, model, create_embeddings

app = Flask(__name__)

# globals
fp = 'static/docs/doc.txt'

# create the embeddings
embeddings, sentences = create_embeddings(fp)
print(embeddings)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    print("Headers:", request.headers)
    print("Raw data:", request.data)

    data = request.get_json(silent=True)
    print("Parsed JSON:", data)

    if not data or "message" not in data:
        return jsonify({"error": "Invalid or missing JSON"}), 400

    query = data["message"]
    threshold = data["threshold"]

    similar = get_similar(model, embeddings, sentences, query, threshold=threshold)

    return jsonify({"matches": similar}), 200



if __name__ == "__main__":
    app.run(port=8080, debug=True)
