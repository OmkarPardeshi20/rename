from flask import Flask, request, send_file, render_template_string
from werkzeug.utils import secure_filename
import os
import tempfile

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Resume Renamer</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 500px;
            margin: 50px auto;
            padding: 20px;
        }

        h1 {
            text-align: center;
        }

        input, button {
            width: 100%;
            padding: 14px;
            margin-top: 12px;
            box-sizing: border-box;
            font-size: 16px;
        }

        button {
            background: #000;
            color: white;
            border: none;
            border-radius: 8px;
        }
    </style>
</head>

<body>

<h1>📄 Resume Renamer</h1>

<form action="/rename" method="POST" enctype="multipart/form-data">

    <label>Select your PDF</label>
    <input type="file" name="pdf" accept=".pdf,application/pdf" required>

    <label>New filename</label>
    <input
        type="text"
        name="filename"
        value="Omkar_Pardeshi_Resume.pdf"
        required
    >

    <button type="submit">
        Rename & Download
    </button>

</form>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/rename", methods=["POST"])
def rename():

    pdf = request.files.get("pdf")
    filename = request.form.get("filename", "").strip()

    if not pdf:
        return "No PDF selected", 400

    if not filename:
        return "Please enter a filename", 400

    filename = secure_filename(filename)

    if not filename.lower().endswith(".pdf"):
        filename += ".pdf"

    temp_dir = tempfile.mkdtemp()
    original_path = os.path.join(temp_dir, "original.pdf")

    pdf.save(original_path)

    return send_file(
        original_path,
        as_attachment=True,
        download_name=filename,
        mimetype="application/pdf"
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)