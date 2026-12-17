
from expert_system import diagnose_plant


test_cases = [
    {
        "plant": "Agave",
        "symptoms": ["wilting", "brown_edges", "dry_soil"],
        "soil": "Dry",
        "sunlight": "High"
    },
    {
        "plant": "Apple",
        "symptoms": ["brown_spots", "yellow_leaves"],
        "soil": "Moist",
        "sunlight": "Moderate"
    },
    {
        "plant": "Amaranth",
        "symptoms": ["yellow_leaves", "slow_growth"],
        "soil": "Moist",
        "sunlight": "Moderate"
    },
    {
        "plant": "Rose",
        "symptoms": ["white_powder", "leaf_curl"],
        "soil": "Moist",
        "sunlight": "High"
    }
]


print("\n🌿 BOTANIQ DIAGNOSTIC TESTING")
print("=" * 55)

for test in test_cases:

    results = diagnose_plant(
        plant_name=test["plant"],
        selected_symptoms=test["symptoms"],
        soil_moisture=test["soil"],
        sunlight=test["sunlight"]
    )

    print(f"\nPlant: {test['plant']}")

    if results:
        diagnosis = results[0]

        print("Assessment:", diagnosis["name"])
        print("Evidence:", diagnosis["evidence_strength"])
        print("Explanation:", diagnosis["explanation"])

        print("Care recommendations:")

        for recommendation in diagnosis["care"]:
            print("-", recommendation)

    else:
        print("No assessment returned.")

    print("-" * 55)
