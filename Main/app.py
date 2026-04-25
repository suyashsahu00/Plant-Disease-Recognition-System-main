import os
import uuid
import numpy as np
import json
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    send_from_directory,
    url_for,
)
import tensorflow as tf

from huggingface_hub import hf_hub_download

# Ensure upload directory creation
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploadimages")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load model from HuggingFace Hub
try:
    print("Downloading model from HuggingFace Hub...")
    MODEL_PATH = hf_hub_download(
        repo_id="suyashsahu00/plant-disease-model",
        filename="plant_disease_recog_model_pwp.keras"
    )
    print("Model downloaded successfully!")
    model = tf.keras.models.load_model(MODEL_PATH)
except Exception as e:
    print(f"Error loading model: {e}")
    # Fallback to local path if running locally and model exists
    LOCAL_MODEL_PATH = os.path.join(BASE_DIR, "models", "plant_disease_recog_model_pwp.keras")
    model = tf.keras.models.load_model(LOCAL_MODEL_PATH)

LABELS = [
    "Apple___Apple_scab",
    "Apple___Black_rot",
    "Apple___Cedar_apple_rust",
    "Apple___healthy",
    "Background_without_leaves",
    "Blueberry___healthy",
    "Cherry___Powdery_mildew",
    "Cherry___healthy",
    "Corn___Cercospora_leaf_spot Gray_leaf_spot",
    "Corn___Common_rust",
    "Corn___Northern_Leaf_Blight",
    "Corn___healthy",
    "Grape___Black_rot",
    "Grape___Esca_(Black_Measles)",
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
    "Grape___healthy",
    "Orange___Haunglongbing_(Citrus_greening)",
    "Peach___Bacterial_spot",
    "Peach___healthy",
    "Pepper,_bell___Bacterial_spot",
    "Pepper,_bell___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Raspberry___healthy",
    "Soybean___healthy",
    "Squash___Powdery_mildew",
    "Strawberry___Leaf_scorch",
    "Strawberry___healthy",
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites Two-spotted_spider_mite",
    "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy",
]

# Load disease details
with open(os.path.join(BASE_DIR, "plant_disease.json"), "r") as f:
    plant_disease_details = json.load(f)

app = Flask(__name__, static_folder="../static", static_url_path="/static")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/uploadimages/<filename>")
def uploaded_images(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)


@app.route("/", methods=["GET"])
def home():
    return render_template("home.html")


def extract_features(image_path):
    img = tf.keras.utils.load_img(image_path, target_size=(160, 160))
    array = tf.keras.utils.img_to_array(img)
    return np.expand_dims(array, axis=0)


def model_predict(image_path):
    img = extract_features(image_path)
    preds = model.predict(img)
    pred_idx = np.argmax(preds)
    pred_label = LABELS[pred_idx]
    # Find details from JSON
    info = next(
        (item for item in plant_disease_details if item["name"] == pred_label), None
    )
    return (
        info
        if info
        else {"name": pred_label, "cause": "Not available", "cure": "Not available"}
    )


@app.route("/upload/", methods=["POST", "GET"])
def uploadimage():
    if request.method == "POST":
        image = request.files["img"]
        unique_name = f"temp_{uuid.uuid4().hex}_{image.filename}"
        file_path = os.path.join(app.config["UPLOAD_FOLDER"], unique_name)
        image.save(file_path)
        prediction = model_predict(file_path)
        return render_template(
            "home.html",
            result=True,
            imagepath=f"/uploadimages/{unique_name}",
            prediction=prediction,
        )
    return redirect("/")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7860))
    app.run(host="0.0.0.0", port=port, debug=False)
