---
title: Plant Disease Recognition
emoji: 🌿
colorFrom: green
colorTo: yellow
sdk: docker
app_port: 7860
pinned: false
license: mit
---
<h1 align="center">🌿 Plant Disease Recognition System</h1>
<p align="center"><em>Deep learning-powered crop disease diagnosis from leaf images — classify 38 diseases across 14 plant species in seconds</em></p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10-3776AB?style=flat-square&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Flask-3.x-000000?style=flat-square&logo=flask&logoColor=white"/>
  <img src="https://img.shields.io/badge/TensorFlow-2.15-FF6F00?style=flat-square&logo=tensorflow&logoColor=white"/>
  <img src="https://img.shields.io/badge/EfficientNet-B4-8B5CF6?style=flat-square"/>
  <img src="https://img.shields.io/badge/HuggingFace-Spaces-FFD21E?style=flat-square&logo=huggingface&logoColor=black"/>
  <img src="https://img.shields.io/badge/Status-Live-22C55E?style=flat-square"/>
  <img src="https://img.shields.io/badge/License-MIT-10B981?style=flat-square"/>
</p>

<p align="center">
  <a href="https://huggingface.co/spaces/suyashsahu00/plant-disease-recognition">
    <img src="https://img.shields.io/badge/🤗%20Live%20Demo-HuggingFace%20Spaces-orange?style=for-the-badge"/>
  </a>
</p>

---

<details>
<summary>📸 <strong>Screenshots & Model Visualizations</strong> (click to expand)</summary>
<br>

### 🏗️ Model Architecture

<p align="center">
  <img src="Main/models/model-diagram/efficientnetb4_model_architecture.png" width="600" alt="EfficientNetB4 Architecture"/>
</p>

### 📊 Dataset Distribution

<table>
  <tr>
    <td><img src="Main/models/model-diagram/dataset_class_distribution.png" width="450" alt="Dataset Class Distribution"/></td>
    <td><img src="Main/models/model-diagram/Distribution of Images Across Plant Disease Classes.png" width="450" alt="Image Distribution"/></td>
  </tr>
</table>

### 📈 Training Performance

<p align="center">
  <img src="Main/models/model-diagram/training_validation_curve_Accuracy_Loss.png" width="600" alt="Training Validation Curves"/>
</p>

### 🎯 Results

<table>
  <tr>
    <td><img src="Main/models/model-diagram/confusion_matrix_test_set.png" width="450" alt="Confusion Matrix"/></td>
    <td><img src="Main/models/model-diagram/efficientnetb4_test_predictions.png" width="450" alt="Test Predictions"/></td>
  </tr>
</table>

</details>

---

## 📌 Table of Contents

- [About](#-about)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Supported Plants &amp; Diseases](#-supported-plants--diseases)
- [Project Structure](#-project-structure)
- [Installation &amp; Run Locally](#-installation--run-locally)
- [Deploy on HuggingFace Spaces](#-deploy-on-huggingface-spaces)
- [Results](#-results)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🔍 About

**Plant Disease Recognition System** is a full-stack web application that uses deep learning to identify plant leaf diseases from uploaded images. The system is built around an **EfficientNetB4** model fine-tuned on the **PlantVillage dataset** (54,305 images), capable of classifying **38 disease types + 1 healthy class** across **14 plant species**.

A farmer or agronomist can simply upload a photo of a leaf, and the system returns:

- 🏷️ **Disease name** (e.g., "Tomato — Late Blight")
- 🔬 **Cause** (e.g., "Pathogen *Phytophthora infestans*")
- 💊 **Cure** (e.g., "Use resistant varieties and fungicides")

---

## ✨ Features

- ✅ **Real-time disease classification** — upload a leaf image, get instant diagnosis
- ✅ **38 disease classes** across 14 plant species (Apple, Tomato, Potato, Corn, Grape, etc.)
- ✅ **Disease details** — automated cause + cure recommendations from curated database
- ✅ **EfficientNetB4 backbone** — transfer learning with >95% validation accuracy
- ✅ **Animated background carousel** — rotating crop field imagery with glassmorphism
- ✅ **Responsive web UI** — Bootstrap 5 with dark navbar and clean upload form
- ✅ **Docker-ready** — one-command deployment to HuggingFace Spaces

---

## 🛠️ Tech Stack

| Category                   | Technology                               |
| -------------------------- | ---------------------------------------- |
| **Language**         | Python 3.10                              |
| **Web Framework**    | Flask 3.x                                |
| **ML Framework**     | TensorFlow / Keras (EfficientNetB4)      |
| **Frontend**         | HTML5, CSS3, Bootstrap 5.3               |
| **Dataset**          | PlantVillage (54,305 images, 39 classes) |
| **Model Input**      | 160 × 160 × 3 RGB images               |
| **Deployment**       | Docker on HuggingFace Spaces             |
| **Image Processing** | Pillow, NumPy                            |

---

## 🌱 Supported Plants & Diseases

<details>
<summary>Click to see all 39 classes</summary>

| #  | Plant         | Condition                       |
| -- | ------------- | ------------------------------- |
| 1  | Apple         | Apple Scab                      |
| 2  | Apple         | Black Rot                       |
| 3  | Apple         | Cedar Apple Rust                |
| 4  | Apple         | Healthy ✅                      |
| 5  | —            | Background (no leaves)          |
| 6  | Blueberry     | Healthy ✅                      |
| 7  | Cherry        | Powdery Mildew                  |
| 8  | Cherry        | Healthy ✅                      |
| 9  | Corn          | Cercospora / Gray Leaf Spot     |
| 10 | Corn          | Common Rust                     |
| 11 | Corn          | Northern Leaf Blight            |
| 12 | Corn          | Healthy ✅                      |
| 13 | Grape         | Black Rot                       |
| 14 | Grape         | Esca (Black Measles)            |
| 15 | Grape         | Leaf Blight                     |
| 16 | Grape         | Healthy ✅                      |
| 17 | Orange        | Huanglongbing (Citrus Greening) |
| 18 | Peach         | Bacterial Spot                  |
| 19 | Peach         | Healthy ✅                      |
| 20 | Pepper (Bell) | Bacterial Spot                  |
| 21 | Pepper (Bell) | Healthy ✅                      |
| 22 | Potato        | Early Blight                    |
| 23 | Potato        | Late Blight                     |
| 24 | Potato        | Healthy ✅                      |
| 25 | Raspberry     | Healthy ✅                      |
| 26 | Soybean       | Healthy ✅                      |
| 27 | Squash        | Powdery Mildew                  |
| 28 | Strawberry    | Leaf Scorch                     |
| 29 | Strawberry    | Healthy ✅                      |
| 30 | Tomato        | Bacterial Spot                  |
| 31 | Tomato        | Early Blight                    |
| 32 | Tomato        | Late Blight                     |
| 33 | Tomato        | Leaf Mold                       |
| 34 | Tomato        | Septoria Leaf Spot              |
| 35 | Tomato        | Spider Mites                    |
| 36 | Tomato        | Target Spot                     |
| 37 | Tomato        | Yellow Leaf Curl Virus          |
| 38 | Tomato        | Mosaic Virus                    |
| 39 | Tomato        | Healthy ✅                      |

</details>

---

## 📁 Project Structure

```
Plant-Disease-Recognition-System/
├── Main/
│   ├── app.py                      # Flask application (entry point)
│   ├── plant_disease.json          # Disease cause & cure database
│   ├── models/
│   │   ├── plant_disease_recog_model_pwp.keras  # Trained EfficientNetB4 (~203 MB)
│   │   └── model-diagram/          # Architecture & result visualizations
│   │       ├── efficientnetb4_model_architecture.png
│   │       ├── confusion_matrix_test_set.png
│   │       ├── training_validation_curve_Accuracy_Loss.png
│   │       ├── dataset_class_distribution.png
│   │       └── efficientnetb4_test_predictions.png
│   ├── templates/
│   │   └── home.html               # Jinja2 template (upload form + results)
│   └── uploadimages/               # Runtime upload directory (gitignored)
├── static/
│   ├── css/
│   │   ├── style.css               # Custom styles & carousel animation
│   │   └── bootstrap.min.css       # Bootstrap 5.3
│   ├── images/
│   │   ├── logo.svg                # PHASAL brand logo
│   │   └── crop_background[1-5].jpg  # Background carousel images
│   └── js/
│       └── bootstrap.bundle.min.js
├── Plant_Disease_detection.ipynb   # Training notebook (EfficientNetB4)
├── Dockerfile                      # HuggingFace Spaces deployment
├── requirements.txt                # Python dependencies
├── .gitignore
├── .env.example                    # Environment variable template
├── LICENSE                         # MIT License
└── README.md                       # ← You are here
```

---

## ⚙️ Installation & Run Locally

### Prerequisites

- Python 3.10+
- pip

### Steps

```bash
# 1. Clone the repo
git clone https://github.com/suyashsahu00/Plant-Disease-Recognition-System.git
cd Plant-Disease-Recognition-System

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate        # Linux/Mac
# venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the Flask app
python Main/app.py
```

> 🌐 App will be available at: **http://localhost:7860**

### Using Docker

```bash
docker build -t plant-disease .
docker run -p 7860:7860 plant-disease
```

---

## 🤗 Deploy on HuggingFace Spaces

### Step 1: Create a HuggingFace Account

Go to [huggingface.co](https://huggingface.co) → Sign Up (free)

### Step 2: Create a New Space

1. Click your profile → **"New Space"**
2. Fill in:
   - **Space name:** `plant-disease-recognition`
   - **SDK:** `Docker`
   - **Visibility:** Public
3. Click **"Create Space"**

### Step 3: Upload Model to HuggingFace Hub (Recommended)

Since the model is ~203 MB, uploading it to HuggingFace Hub is better than including it in the Space repo:

```bash
# Install HuggingFace CLI
pip install huggingface_hub

# Login
huggingface-cli login

# Upload model
huggingface-cli upload suyashsahu00/plant-disease-model \
    Main/models/plant_disease_recog_model_pwp.keras \
    plant_disease_recog_model_pwp.keras
```

### Step 4: Push Code to Space

```bash
# Clone the Space repo
git clone https://huggingface.co/spaces/suyashsahu00/plant-disease-recognition
cd plant-disease-recognition

# Copy your project files (exclude model, uploads, large files)
# Then push:
git add .
git commit -m "🌿 Initial deployment - Plant Disease Recognition"
git push
```

### Step 5: Wait for Build

- Watch logs in the **"Logs"** tab
- Build takes 3–8 minutes (TensorFlow is large)
- Your app will be live at: `https://huggingface.co/spaces/suyashsahu00/plant-disease-recognition`

### ⚠️ Common Issues & Fixes

| Error               | Fix                                                        |
| ------------------- | ---------------------------------------------------------- |
| Port error          | Ensure app runs on port**7860** (already configured) |
| Module not found    | Add missing package to `requirements.txt`                |
| Model too large     | Upload model to HF Hub, load with `hf_hub_download()`    |
| Timeout on startup  | Model loads at startup (~10s) — this is normal            |
| OOM (Out of Memory) | Request upgraded hardware in Space settings                |

---

## 📊 Results

| Metric                        | Value                                    |
| ----------------------------- | ---------------------------------------- |
| **Validation Accuracy** | >95%                                     |
| **Model**               | EfficientNetB4 (transfer learning)       |
| **Dataset**             | 54,305 images across 39 classes          |
| **Training**            | 25 epochs, batch size 32, Adam optimizer |
| **Input Size**          | 160 × 160 × 3                          |
| **Hardware**            | NVIDIA RTX 4050 GPU                      |
| **Training Time**       | ~2 hours                                 |

> 📄 **[Read the full Project Report (PDF)](docs/Project_Report.pdf)** — detailed methodology, architecture decisions, and analysis.

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. **Fork** the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m "Add amazing feature"`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a **Pull Request**

### Ideas for Contribution

- 🌍 Add multi-language support (Hindi, Spanish, etc.)
- 📱 Progressive Web App (PWA) support
- 📊 Confidence score visualization
- 🗺️ Geographical disease mapping
- 🔔 Disease outbreak alerts

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  Made with 💙 by <a href="https://github.com/suyashsahu00">Suyash Sahu</a>
  <br>
  <em>Built during Vocational Training at IIIT Naya Raipur</em>
</p>
