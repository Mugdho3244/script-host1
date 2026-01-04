from flask import Flask, request, send_from_directory, jsonify
import os

app = Flask(__name__)
# The folder where scripts will be stored on Render
STORAGE_DIR = "registry"

if not os.path.exists(STORAGE_DIR):
    os.makedirs(STORAGE_DIR)

@app.route('/')
def home():
    files = os.listdir(STORAGE_DIR)
    return jsonify({"status": "online", "scripts": files})

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return "No file part", 400
    file = request.files['file']
    if file.filename == '':
        return "No selected file", 400
    file.save(os.path.join(STORAGE_DIR, file.filename))
    return "Upload successful!", 200

@app.route('/download/<filename>')
def download(filename):
    return send_from_directory(STORAGE_DIR, filename)

if __name__ == '__main__':
    # Render provides a $PORT environment variable
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
