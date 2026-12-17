
# ==========================================
# BOTANIQ - PLANT IMAGE ANALYZER
# ==========================================

import cv2
import numpy as np
from PIL import Image


# ==========================================
# IMAGE PREPROCESSING
# ==========================================

def preprocess_image(uploaded_image):

    """
    Convert uploaded image into an OpenCV image
    and resize it for analysis.
    """

    image = Image.open(uploaded_image).convert("RGB")

    image_array = np.array(image)

    # Resize image while maintaining aspect ratio

    height, width = image_array.shape[:2]

    max_dimension = 800

    scale = min(
        max_dimension / width,
        max_dimension / height,
        1.0
    )

    new_width = int(width * scale)
    new_height = int(height * scale)

    resized_image = cv2.resize(
        image_array,
        (new_width, new_height)
    )

    # Convert RGB to HSV

    hsv_image = cv2.cvtColor(
        resized_image,
        cv2.COLOR_RGB2HSV
    )

    return resized_image, hsv_image


# ==========================================
# COLOUR-BASED VISUAL ANALYSIS
# ==========================================

def analyze_image(uploaded_image):

    """
    Analyse visible colour patterns in a plant image.

    This is a preliminary image-processing system,
    not a confirmed plant disease classifier.
    """

    rgb_image, hsv_image = preprocess_image(
        uploaded_image
    )

    # --------------------------------------
    # DEFINE COLOUR RANGES
    # --------------------------------------

    # Green pixels

    green_lower = np.array([35, 40, 40])
    green_upper = np.array([85, 255, 255])

    # Yellow pixels

    yellow_lower = np.array([15, 50, 50])
    yellow_upper = np.array([35, 255, 255])

    # Brown pixels

    brown_lower = np.array([5, 50, 20])
    brown_upper = np.array([25, 255, 180])

    # --------------------------------------
    # CREATE COLOUR MASKS
    # --------------------------------------

    green_mask = cv2.inRange(
        hsv_image,
        green_lower,
        green_upper
    )

    yellow_mask = cv2.inRange(
        hsv_image,
        yellow_lower,
        yellow_upper
    )

    brown_mask = cv2.inRange(
        hsv_image,
        brown_lower,
        brown_upper
    )

    # --------------------------------------
    # CALCULATE PIXEL PERCENTAGES
    # --------------------------------------

    total_pixels = hsv_image.shape[0] * hsv_image.shape[1]

    green_percentage = (
        np.count_nonzero(green_mask) / total_pixels
    ) * 100

    yellow_percentage = (
        np.count_nonzero(yellow_mask) / total_pixels
    ) * 100

    brown_percentage = (
        np.count_nonzero(brown_mask) / total_pixels
    ) * 100

    # --------------------------------------
    # IDENTIFY VISUAL OBSERVATIONS
    # --------------------------------------

    findings = []

    recommendations = []

    if yellow_percentage >= 10:

        findings.append(
            "Noticeable yellow-coloured regions detected."
        )

        recommendations.append(
            "Inspect leaves for yellowing and check "
            "watering and nutrient conditions."
        )

    if brown_percentage >= 10:

        findings.append(
            "Noticeable brown-coloured regions detected."
        )

        recommendations.append(
            "Inspect leaves for brown patches, dryness "
            "or possible tissue damage."
        )

    if green_percentage < 10:

        findings.append(
            "Relatively little green colour was detected."
        )

        recommendations.append(
            "Check image quality and inspect the plant "
            "for leaf discoloration or damage."
        )

    if not findings:

        findings.append(
            "No prominent yellow or brown colour pattern "
            "was detected by the current image rules."
        )

        recommendations.append(
            "Continue monitoring the plant and check "
            "for other visible symptoms."
        )

    # --------------------------------------
    # RETURN ANALYSIS REPORT
    # --------------------------------------

    return {

        "green_percentage": round(
            green_percentage, 2
        ),

        "yellow_percentage": round(
            yellow_percentage, 2
        ),

        "brown_percentage": round(
            brown_percentage, 2
        ),

        "findings": findings,

        "recommendations": recommendations,

        "processed_image": rgb_image

    }
