import logging
from flask import Flask, request

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)


@app.route("/log", methods=["POST"])
def log_event():
    data = request.json
    logging.info(f"SAFE SERVER LOG: {data}")
    return "Logged", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9000)
