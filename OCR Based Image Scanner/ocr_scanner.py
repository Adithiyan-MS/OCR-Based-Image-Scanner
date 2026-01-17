from flask import Flask, request, jsonify, send_from_directory
from PIL import Image, ImageEnhance
import pytesseract
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'input'
app.config['OUTPUT_FOLDER'] = 'output'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract_OCR\tesseract.exe'

def enhance_image(image_path):
    img = Image.open(image_path)
    img = img.resize((img.width * 2, img.height * 2), Image.LANCZOS)
    img = ImageEnhance.Sharpness(img).enhance(2.0)
    img = ImageEnhance.Contrast(img).enhance(2.0)
    img = ImageEnhance.Brightness(img).enhance(1.2)
    output_path = os.path.join(app.config['OUTPUT_FOLDER'], 'processed.png')
    img.save(output_path)
    return output_path

def perform_ocr(img_path, lang="tam+eng"):
    custom_config = f'--oem 1 --psm 6 -l {lang}'
    return pytesseract.image_to_string(Image.open(img_path), config=custom_config)

@app.route('/ocr', methods=['POST'])
def ocr_api():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400

    image = request.files['image']
    lang = request.form.get('language', 'tam+eng')

    input_path = os.path.join(app.config['UPLOAD_FOLDER'], image.filename)
    image.save(input_path)

    processed_path = enhance_image(input_path)
    result_text = perform_ocr(processed_path, lang)

    output_filename = os.path.splitext(image.filename)[0] + '.txt'
    output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(result_text)

    return jsonify({'text': result_text, 'filename': output_filename})

@app.route('/')
def serve_index():
    return send_from_directory('static', 'index.html')

@app.route('/script.js')
def serve_script():
    return send_from_directory('static', 'script.js')

if __name__ == '__main__':
    app.run(debug=True)
