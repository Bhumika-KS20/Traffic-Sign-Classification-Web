# TrafficVision AI — Traffic Sign Classification Platform

A premium, modern AI web application for real-time **Traffic Sign Recognition** using Deep Convolutional Neural Networks (CNN) trained on the **German Traffic Sign Recognition Benchmark (GTSRB)** dataset.

Powered directly by the user's trained Keras model (`best_model.h5`), this application features a clean, light-themed computer-vision product interface with sub-15ms inference latency, top-5 probability distribution analysis, driver safety guidance, and tensor input visualizers.

---

## 🌟 Key Features

- **Genuine Model Inference**: Runs `best_model.h5` natively via TensorFlow 2.x / Keras without any hardcoded or fake predictions.
- **43 GTSRB Traffic Sign Classes**: Accurately classifies speed limits, prohibitory signs, warning hazards, priority road markers, mandatory directional arrows, and restriction ends.
- **Drag-and-Drop Interactive Workspace**: Upload, preview, and classify real road photos with real-time HUD scanning reticles.
- **Preprocessed Tensor Comparison**: Inspect the exact `32×32 RGB` matrix fed into the neural network alongside the high-res uploaded photo.
- **Top 5 Probabilities Breakdown**: Interactive bar chart displaying top candidate predictions and confidence distribution.
- **Driver Safety Guidance**: Provides official sign descriptions and actionable driving advice based on classified road conditions.
- **Premium Light Product Aesthetic**: Sophisticated off-white (`#F8FAFC`) background, deep slate typography (`#0F172A`), traffic-sign red (`#EF4444`) and orange (`#F97316`) accents, clean cards, and smooth micro-animations.

---

## 🏗 System Architecture

```
Traffic-Sign-Classification-Web/
├── app.py                  # Python Flask Web Server & REST API
├── gtsrb_labels.py         # Complete metadata for 43 GTSRB sign classes
├── best_model.h5           # Trained TensorFlow/Keras Sequential CNN Model
├── static/                 # Single Page Application Frontend
│   ├── index.html          # Semantic HTML5 Application Structure
│   ├── css/
│   │   └── style.css       # Vanilla CSS Light Vision Design System
│   └── js/
│       └── main.js         # Vanilla ES6 Async Logic & Canvas Visualizer
└── README.md               # Setup & Local Execution Guide
```

### Model Topology (`best_model.h5`)

- **Input Tensor**: `(32, 32, 3)` — RGB image scaled to `[0.0, 1.0]` (`image_array / 255.0`)
- **Total Parameters**: 1,361,997 (5.20 MB)
- **Architecture**:
  - **Conv2D Block 1**: 2× Conv2D (32 filters, 3×3) + BatchNormalization + MaxPooling2D (2×2) + Dropout (0.2)
  - **Conv2D Block 2**: 2× Conv2D (64 filters, 3×3) + BatchNormalization + MaxPooling2D (2×2) + Dropout (0.2)
  - **Conv2D Block 3**: 2× Conv2D (128 filters, 3×3) + BatchNormalization + MaxPooling2D (2×2) + Dropout (0.3)
  - **Dense Classifier**: Flatten (2048) → Dense (512) + BatchNormalization + Dropout (0.5) → Dense (43, Softmax)

---

## 🚀 Setup & Local Running Instructions

### Prerequisites

- **Python 3.10+** (Tested on Python 3.13)
- **pip** package manager

### Step 1: Install Required Packages

Install the Python dependencies using `pip`:

```bash
pip install flask flask-cors tensorflow pillow numpy h5py
```

### Step 2: Launch the Application Server

Run `app.py` to initialize the Flask server and load `best_model.h5`:

```bash
python app.py
```

Expected startup output:
```
[*] Loading TensorFlow model from: best_model.h5
[+] Model loaded successfully!
    Input shape: (None, 32, 32, 3)
    Output shape: (None, 43)
[*] Starting Traffic Sign Classifier Web Server on http://localhost:5000
```

### Step 3: Open in Browser

Open your web browser and navigate to:
```
http://localhost:5000
```

---

## 📡 API Endpoints

### `POST /api/classify`
Classifies an uploaded traffic sign image.

- **Request Payload**:
  - `multipart/form-data`: `image` file field
  - OR `application/json`: `{ "image": "data:image/png;base64,..." }`
- **Response**:
```json
{
  "success": true,
  "class_id": 14,
  "name": "Stop",
  "category": "Priority/Prohibitory",
  "color": "#B91C1C",
  "description": "Mandatory requirement to come to a full stop and yield to all traffic.",
  "advice": "Come to a complete standstill behind the stop line. Proceed only when clear.",
  "confidence": 99.85,
  "top_5": [
    { "class_id": 14, "name": "Stop", "confidence": 99.85, "color": "#B91C1C" },
    { "class_id": 13, "name": "Yield", "confidence": 0.12, "color": "#94a3b8" }
  ],
  "preprocessed_thumbnail": "data:image/png;base64,...",
  "latency_ms": 14.2
}
```

### `GET /api/model-info`
Returns specifications, total parameters, and input tensor requirements for `best_model.h5`.

### `GET /api/health`
Health check status of the backend API and TensorFlow model loading state.

---

## 🎨 Design Philosophy

This project strictly avoids generic dark themes or low-effort AI dashboard templates. It follows a **light, high-end computer vision product design system**:
- **Background**: Soft off-white `#F8FAFC` and crisp white surface cards.
- **Typography**: Clean, readable sans-serif (`Plus Jakarta Sans`) combined with monospace metrics font (`JetBrains Mono`).
- **Accents**: Authentic traffic-sign red (`#EF4444`) and safety orange (`#F97316`) with fine borders and soft ambient box-shadows.

---

## 📄 License
This application is created for developer portfolio and demonstration purposes.
