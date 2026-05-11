from core import brain as a
from flask import Flask, request, jsonify

cortex = Flask(__name__)

@cortex.route("/", methods=["GET", "POST"])
def call():
    if request.method == "GET":
        query = request.args.get("q")
    else:
        data = request.get_json(silent=True)
        query = data.get("q") if data else None

    if not query:
        return jsonify({"error": "No query provided"}), 400

    try:
        result = a.bot(query)
        return jsonify({"response": result})
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    cortex.run(debug=True,port=3000)