from pathlib import Path

import cv2
import numpy as np
import tensorflow as tf
import json

MODEL_PATH = Path(__file__).resolve().parent.parent / "font_model.h5"

CLASS_PATH = Path(__file__).resolve().parent.parent / "class_names.json"

with open(CLASS_PATH, "r") as f:
    CLASS_NAMES = json.load(f)
IMAGE_SIZE = (256, 96)


def predict_font(image_bytes: bytes) -> dict:
    if not MODEL_PATH.exists():
        raise ValueError("font_model.h5 not found. Run generate_font_dataset.py and train_model.py first.")

    image_array = np.frombuffer(image_bytes, dtype=np.uint8)
    image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError("Invalid image uploaded.")

    resized = cv2.resize(image, IMAGE_SIZE)
    normalized = resized.astype("float32") / 255.0
    input_tensor = np.expand_dims(normalized, axis=0)

    model = tf.keras.models.load_model(MODEL_PATH)
    predictions = model.predict(input_tensor, verbose=0)[0]
    class_index = int(np.argmax(predictions))
    confidence = round(float(predictions[class_index]) * 100, 2)

    return {
        "predicted_font": CLASS_NAMES[class_index],
        "confidence": confidence,
    }
