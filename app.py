import os
import time
import io
import base64
import numpy as np
from PIL import Image
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import tensorflow as tf
# Robust path resolution for root & Vercel serverless contexts
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, 'best_model.h5')
if not os.path.exists(MODEL_PATH):
    alt_path = os.path.join(os.path.dirname(BASE_DIR), 'best_model.h5')
    if os.path.exists(alt_path):
        MODEL_PATH = alt_path

STATIC_DIR = os.path.join(BASE_DIR, 'static')
if not os.path.exists(STATIC_DIR):
    alt_static = os.path.join(os.path.dirname(BASE_DIR), 'static')
    if os.path.exists(alt_static):
        STATIC_DIR = alt_static

app = Flask(__name__, static_folder=STATIC_DIR, static_url_path='')
CORS(app)

print(f"[*] Loading TensorFlow model from: {MODEL_PATH}", flush=True)

try:
    model = tf.keras.models.load_model(MODEL_PATH)
    print(f"[+] Model loaded successfully!", flush=True)
    print(f"    Input shape: {model.input_shape}", flush=True)
    print(f"    Output shape: {model.output_shape}", flush=True)
except Exception as e:
    print(f"[!] Error loading model: {e}", flush=True)
    model = None

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve_spa(path):
    """Serve static files or fall back to index.html for SPA routes."""
    if path != "" and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'online',
        'model_loaded': model is not None,
        'framework': 'TensorFlow 2.x / Keras 3.x',
        'timestamp': time.time()
    })

@app.route('/api/model-info', methods=['GET'])
def model_info():
    """Return model architecture and dataset specs."""
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    return jsonify({
        'model_name': 'GTSRB Sequential ConvNet',
        'input_shape': [32, 32, 3],
        'num_classes': 43,
        'total_params': 1361997,
        'trainable_params': 1360075,
        'architecture': [
            {'layer': 'Conv2D Block 1', 'output': '32x32x32', 'description': '2x Conv2D (3x3) + BatchNorm + MaxPool + Dropout'},
            {'layer': 'Conv2D Block 2', 'output': '16x16x64', 'description': '2x Conv2D (3x3) + BatchNorm + MaxPool + Dropout'},
            {'layer': 'Conv2D Block 3', 'output': '8x8x128', 'description': '2x Conv2D (3x3) + BatchNorm + MaxPool + Dropout'},
            {'layer': 'Dense Classifier', 'output': '512', 'description': 'Flatten + Dense(512) + BatchNorm + Dropout'},
            {'layer': 'Output Layer', 'output': '43', 'description': 'Dense(43) with Softmax Activation'}
        ],
        'dataset': 'German Traffic Sign Recognition Benchmark (GTSRB)',
        'classes_count': len(GTSRB_LABELS)
    })

def preprocess_image(image_bytes):
    """
    Preprocess raw image bytes for Keras model prediction.
    - Convert to RGB
    - Save 32x32 preprocessed thumbnail base64 for UI visualizer
    - Scale pixels to [0.0, 1.0]
    - Reshape to (1, 32, 32, 3)
    """
    img = Image.open(io.BytesIO(image_bytes))
    
    # Handle transparency or palette modes by converting to RGB
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    # High-quality resize to model input dimensions (32x32)
    img_resized = img.resize((32, 32), Image.Resampling.BICUBIC)
    
    # Create Base64 string of the exact 32x32 thumbnail
    buffered = io.BytesIO()
    img_resized.save(buffered, format="PNG")
    thumbnail_b64 = "data:image/png;base64," + base64.b64encode(buffered.getvalue()).decode('utf-8')
    
    # Normalize numpy array to [0.0, 1.0]
    img_array = np.array(img_resized, dtype=np.float32) / 255.0
    img_tensor = np.expand_dims(img_array, axis=0)
    
    return img_tensor, thumbnail_b64

@app.route('/api/classify', methods=['POST'])
def classify():
    """
    Classify uploaded traffic sign image.
    Accepts multipart/form-data with 'image' file OR JSON body with base64 'image'.
    Returns predicted class, confidence %, top-5 distribution, and preprocessed thumbnail.
    """
    if model is None:
        return jsonify({'error': 'TensorFlow model is not loaded on server.'}), 500
    
    image_bytes = None
    
    if 'image' in request.files:
        file = request.files['image']
        if file.filename != '':
            image_bytes = file.read()
    elif request.is_json and 'image' in request.json:
        b64_data = request.json['image']
        if ',' in b64_data:
            b64_data = b64_data.split(',')[1]
        try:
            image_bytes = base64.b64decode(b64_data)
        except Exception as e:
            return jsonify({'error': f'Invalid base64 image data: {str(e)}'}), 400

    if not image_bytes:
        return jsonify({'error': 'No image file provided in request.'}), 400

    try:
        start_time = time.time()
        
        # Preprocess image
        img_tensor, thumbnail_b64 = preprocess_image(image_bytes)
        
        # Inference with Keras model
        raw_predictions = model.predict(img_tensor, verbose=0)[0]
        
        latency_ms = round((time.time() - start_time) * 1000, 2)
        
        # Top 1 Prediction
        predicted_class_id = int(np.argmax(raw_predictions))
        confidence = float(raw_predictions[predicted_class_id]) * 100.0
        
        # Top 5 Predictions
        top_5_indices = np.argsort(raw_predictions)[::-1][:5]
        top_5 = []
        for idx in top_5_indices:
            idx_int = int(idx)
            info = get_label_info(idx_int)
            top_5.append({
                'class_id': idx_int,
                'name': info['name'],
                'category': info['category'],
                'color': info['color'],
                'confidence': round(float(raw_predictions[idx_int]) * 100.0, 2)
            })
            
        main_label_info = get_label_info(predicted_class_id)
        
        return jsonify({
            'success': True,
            'class_id': predicted_class_id,
            'name': main_label_info['name'],
            'category': main_label_info['category'],
            'color': main_label_info['color'],
            'description': main_label_info['description'],
            'advice': main_label_info['advice'],
            'confidence': round(confidence, 2),
            'top_5': top_5,
            'preprocessed_thumbnail': thumbnail_b64,
            'latency_ms': latency_ms
        })
        
    except Exception as e:
        print(f"[!] Classification error: {e}")
        return jsonify({'error': f'Failed to process image: {str(e)}'}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"[*] Starting Traffic Sign Classifier Web Server on http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=False)
