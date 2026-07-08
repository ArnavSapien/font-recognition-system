from pathlib import Path
import cv2
import numpy as np
import tensorflow as tf
import json

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "font_model.h5"
CLASS_PATH = BASE_DIR / "class_names.json"

IMAGE_SIZE = (256, 96)  # cv2 uses width, height

if not MODEL_PATH.exists():
    raise ValueError("font_model.h5 not found.")

with open(CLASS_PATH, "r") as f:
    CLASS_NAMES = json.load(f)

model = tf.keras.models.load_model(MODEL_PATH)


def predict_font(image_bytes: bytes) -> dict:
    image_array = np.frombuffer(image_bytes, dtype=np.uint8)
    image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

    if image is None:
        raise ValueError("Invalid image uploaded.")

    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    resized = cv2.resize(image, IMAGE_SIZE)

    input_tensor = np.expand_dims(resized.astype("float32"), axis=0)

    predictions = model.predict(input_tensor, verbose=0)[0]

    class_index = int(np.argmax(predictions))
    confidence = round(float(predictions[class_index]) * 100, 2)

    top5 = np.argsort(predictions)[-5:][::-1]

    return {
        "predicted_font": CLASS_NAMES[class_index],
        "confidence": confidence,
        "top_5": [
            {
                "font": CLASS_NAMES[int(i)],
                "confidence": round(float(predictions[int(i)]) * 100, 2),
            }
            for i in top5
        ],
    }