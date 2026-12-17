
# ==========================================
# BOTANIQ - DEEP LEARNING DISEASE DETECTOR
# ==========================================

import torch
from PIL import Image
from transformers import (
    MobileNetV2ImageProcessor,
    MobileNetV2ForImageClassification
)

MODEL_NAME = (
    "linkanjarad/mobilenet_v2_1.0_224-plant-disease-identification"
)

model = None
processor = None


# ==========================================
# LOAD MODEL
# ==========================================

def load_model():

    global model, processor

    if model is None:

        print("Loading BotaniQ AI model...")

        processor = MobileNetV2ImageProcessor.from_pretrained(
            MODEL_NAME
        )

        model = MobileNetV2ForImageClassification.from_pretrained(
            MODEL_NAME
        )

        model.eval()

        print("BotaniQ AI model loaded successfully!")

    return model, processor


# ==========================================
# PREDICT PLANT DISEASE
# ==========================================

def predict_plant_disease(uploaded_image):

    # Accept an image path or PIL image
    if isinstance(uploaded_image, Image.Image):

        image = uploaded_image.convert("RGB")

    else:

        image = Image.open(
            uploaded_image
        ).convert("RGB")

    # Load model
    classifier, image_processor = load_model()

    # Preprocess image
    inputs = image_processor(
        images=image,
        return_tensors="pt"
    )

    # Run prediction
    with torch.no_grad():

        outputs = classifier(**inputs)

        probabilities = torch.softmax(
            outputs.logits,
            dim=-1
        )[0]

    # Get top 3 predictions
    top_predictions = torch.topk(
        probabilities,
        k=3
    )

    results = []

    for score, index in zip(
        top_predictions.values,
        top_predictions.indices
    ):

        label = classifier.config.id2label[
            index.item()
        ]

        results.append({

            "disease": label,

            "confidence": round(
                score.item() * 100,
                2
            )

        })

    return results
