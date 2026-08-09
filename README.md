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
├── api/
│   └── index.py            # Vercel Serverless Entrypoint (WSGI Flask Handler)
├── app.py                  # Python Flask Application & ML Inference Backend
├── gtsrb_labels.py         # Complete metadata for 43 GTSRB sign classes
├── best_model.h5           # Trained TensorFlow/Keras Sequential CNN Model
├── requirements.txt        # Production dependencies for Vercel Python Functions
├── vercel.json             # Vercel Routing & Serverless Function Manifest
├── static/                 # Single Page Application Frontend
│   ├── index.html          # Semantic HTML5 Application Structure
│   ├── css/
│   │   └── style.css       # Vanilla CSS Light Vision Design System
│   └── js/
│       └── main.js         # Vanilla ES6 Async Logic & Canvas Visualizer
└── README.md               # Setup & Deployment Instructions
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

## ☁️ Deploying on Vercel

This repository is pre-configured for direct deployment on **Vercel** via GitHub.

### Step-by-Step Vercel Deployment:

1. Push your repository code to **GitHub**.
2. Log in to your [Vercel Dashboard](https://vercel.com/dashboard) and click **Add New...** -> **Project**.
3. Import your GitHub repository.
4. Framework Preset: Choose **Other** (Vercel automatically detects `vercel.json` and `api/index.py`).
5. Root Directory: `./` (default).
6. Click **Deploy**.

Vercel will build the Python Serverless Function (`api/index.py`), mount static frontend assets under `/`, and route API requests (`/api/classify`, `/api/health`, `/api/model-info`) to Flask.

---

## 🚀 Local Setup & Execution

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run Local Flask Server

```bash
python app.py
```

Expected startup output:
```
[*] Loading TensorFlow model from: .../best_model.h5
[+] Model loaded successfully!
    Input shape: (None, 32, 32, 3)
    Output shape: (None, 43)
[*] Starting Traffic Sign Classifier Web Server on http://localhost:5000
```

### Step 3: Open in Browser

Navigate to `http://localhost:5000`.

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

## 📄 License
This application is created for developer portfolio and demonstration purposes.
