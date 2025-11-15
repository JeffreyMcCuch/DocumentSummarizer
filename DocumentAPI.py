from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename
import PyPDF2

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB limit

@app.route('/summarize', methods=['POST'])
def summarize():
    # Check if file is present
    if 'pdf_file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['pdf_file']
    mode = request.form.get('mode', 'paragraph')
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Extract text from PDF
    try:
        reader = PyPDF2.PdfReader(file)
        text = "".join(page.extract_text() for page in reader.pages)
        
        # TODO: Add your AI summarization logic here
        summary = f"Summary ({mode}):\n{text[:500]}..."  # Placeholder
        
        return jsonify({'summary': summary}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)