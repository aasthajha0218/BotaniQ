
from ml_disease_detector import predict_plant_disease

from PIL import Image

import sys


image_path = sys.argv[1]

image = Image.open(image_path)

results = predict_plant_disease(image)

print("\nBOTANIQ ML PREDICTIONS")
print("======================")

for result in results:

    print(
        result["disease"],
        "-",
        str(result["confidence"]) + "%"
    )
