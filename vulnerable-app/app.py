from flask import Flask, request, send_from_directory

import os
import requests

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

SAFE_SERVER_URL = "http://safe-server:9000/log"


@app.route("/")
def index():
    return """
    <h1>Insecure File Upload Lab</h1>
    <form action="/upload" method="post" enctype="multipart/form-data">
        <input type="file" name="file">
        <button type="submit">Upload</button>
    </form>
    """


@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return "No file part!"

    file = request.files["file"]
    filename = file.filename

    # ⚠ Vulnerability: No file type validation
    file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    # Notify safe server
    try:
        requests.post(SAFE_SERVER_URL, json={"event": f"Uploaded file: {filename}"})
    except:
        pass

    return f"File uploaded successfully: {filename}"


@app.route("/uploads/<path:filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
