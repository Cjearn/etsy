from flask import Flask, render_template, request, jsonify, send_file
import os
import shutil
from utils import optimize_images, create_zip_archive, clear_directory

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
PROCESSED_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'processed')
ZIP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'optimized_images.zip')

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['PROCESSED_FOLDER'] = PROCESSED_FOLDER

# Create necessary directories
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def handle_upload():
    # Clean up previous runs
    clear_directory(UPLOAD_FOLDER)
    clear_directory(PROCESSED_FOLDER)
    if os.path.exists(ZIP_PATH):
        os.unlink(ZIP_PATH)

    base_name = request.form.get('baseName', '').strip()
    if not base_name:
        return jsonify({'error': 'Main keyword (base name) is required.'}), 400

    # Handle Images
    images = request.files.getlist('images')
    if not images or images[0].filename == '':
        return jsonify({'error': 'No images uploaded.'}), 400

    for file in images:
        if file and file.filename:
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(file_path)

    # Handle Keywords
    keywords = []
    keywords_file = request.files.get('keywordsFile')
    manual_keywords = request.form.get('manualKeywords', '')

    if keywords_file and keywords_file.filename != '':
        content = keywords_file.read().decode('utf-8')
        keywords.extend([line.strip() for line in content.splitlines() if line.strip()])
    
    if manual_keywords:
        keywords.extend([k.strip() for k in manual_keywords.split(',') if k.strip()])

    if not keywords:
        return jsonify({'error': 'Keywords are required (either via file or text).'}), 400

    api_key = request.form.get('apiKey', '').strip()

    # Process Images
    messages = optimize_images(UPLOAD_FOLDER, PROCESSED_FOLDER, base_name, keywords, api_key)
    
    # Create ZIP
    create_zip_archive(PROCESSED_FOLDER, ZIP_PATH)

    return jsonify({
        'message': 'Processing complete!',
        'details': messages,
        'download_url': '/download'
    })

@app.route('/download')
def download_zip():
    if not os.path.exists(ZIP_PATH):
        return "File not found", 404
        
    return send_file(
        ZIP_PATH,
        as_attachment=True,
        download_name='SEO_Optimized_Images.zip',
        mimetype='application/zip'
    )

if __name__ == '__main__':
    print("🚀 Starting SEO Image Processor Platform on http://127.0.0.1:5000")
    app.run(host='127.0.0.1', port=5000, debug=True)
