from pathlib import Path
import json
import tensorflow as tf
from tensorflow.keras import layers, models


TRAIN_DIR = Path("dataset/train")
TEST_DIR = Path("dataset/test")
IMAGE_SIZE = (96, 256)
BATCH_SIZE = 16
EPOCHS = 5


def build_model(num_classes: int) -> tf.keras.Model:
    model = models.Sequential(
        [
            layers.Input(shape=(96, 256, 3)),
            layers.Rescaling(1.0 / 255),
            layers.Conv2D(32, 3, activation="relu"),
            layers.MaxPooling2D(),
            layers.Conv2D(64, 3, activation="relu"),
            layers.MaxPooling2D(),
            layers.Flatten(),
            layers.Dense(128, activation="relu"),
            layers.Dense(num_classes, activation="softmax"),
        ]
    )
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    return model


def main():
    if not TRAIN_DIR.exists():
        raise FileNotFoundError("Run generate_font_dataset.py before training the model.")

    train_ds = tf.keras.utils.image_dataset_from_directory(
        TRAIN_DIR,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
    )

    test_ds = tf.keras.utils.image_dataset_from_directory(
        TEST_DIR,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
    )

    # Save class names in the same order used by TensorFlow
    with open("class_names.json", "w") as f:
        json.dump(train_ds.class_names, f)

    model = build_model(len(train_ds.class_names))
    model.fit(train_ds, validation_data=test_ds, epochs=EPOCHS)
    model.save("font_model.h5")

    print("Training complete.")
    print(f"Classes: {train_ds.class_names}")
    print("Saved model as font_model.h5")
    print("Saved class names as class_names.json")

if __name__ == "__main__":
    main()
