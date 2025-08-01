from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
import pytesseract
import pickle
import numpy as np
import base64
import io
import re

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Set path ke tesseract.exe 
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load model and vectorizer (using latest flexible model)
with open('models/scam_model.pkl', 'rb') as f:
    model = pickle.load(f)
with open('models/vectorizer.pkl', 'rb') as f:
    vectorizer = pickle.load(f)

def preprocess_text(text):
    """Clean and preprocess text (same as training)"""
    # Convert to lowercase
    text = text.lower()
    # Remove special characters but keep spaces
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    # Remove extra whitespace
    text = ' '.join(text.split())
    return text

def predict_scam(text):
    # Preprocess the text
    processed_text = preprocess_text(text)
    
    # Vectorize the text
    X = vectorizer.transform([processed_text])
    
    # Make prediction
    pred = model.predict(X)[0]
    prob = model.predict_proba(X)[0][pred]
    
    return 'Scam/Spam' if pred == 1 else 'Not Scam (Ham)', prob

@app.route('/analyze', methods=['POST'])
def analyze_image():
    try:
        # Get image data from request
        data = request.get_json()
        image_data = data['image'].split(',')[1]  # Remove data:image/...;base64,
        
        # Decode base64 image
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))
        
        # Extract text using OCR
        text = pytesseract.image_to_string(image)
        
        if text.strip():
            # Analyze with AI
            label, prob = predict_scam(text)
            
            return jsonify({
                'success': True,
                'result': {
                    'label': label,
                    'confidence': prob,
                    'is_scam': label == 'Scam/Spam',
                    'extracted_text': text[:200] + "..." if len(text) > 200 else text
                }
            })
        else:
            return jsonify({
                'success': False,
                'error': 'No text detected in image'
            })
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'message': 'AI Scam Detector API is running',
        'model_accuracy': '81.5%'
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000) 