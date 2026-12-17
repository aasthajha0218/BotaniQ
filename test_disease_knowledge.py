
from disease_knowledge import (
    PLANT_DISEASES,
    get_diseases_for_plant,
    get_disease_statistics
)

print("\n🌿 BOTANIQ DISEASE KNOWLEDGE TEST")
print("=" * 50)

stats = get_disease_statistics()

print("Total disease patterns:", stats["total_disease_patterns"])
print("Plants covered:", stats["plants_covered"])

print("\nTesting plant-specific disease retrieval:")

test_plants = [
    "Tomato",
    "Mango",
    "Apple",
    "Rice",
    "Rose",
    "Banana",
    "Agave",
    "Money Plant"
]

for plant in test_plants:

    diseases = get_diseases_for_plant(plant)

    print(f"\n{plant}: {len(diseases)} disease patterns")

    for disease in diseases:
        print(" -", disease["name"])

print("\nChecking database structure:")

for disease in PLANT_DISEASES:

    required_fields = [
        "name",
        "plants",
        "required_any",
        "supporting",
        "explanation",
        "care"
    ]

    for field in required_fields:
        assert field in disease, (
            f"Missing {field} in {disease['name']}"
        )

print("\nAll database structure checks passed!")
print("🌱 DISEASE KNOWLEDGE TEST COMPLETE")
