
from knowledge_base import (
    PLANTS,
    SYMPTOMS,
    DISEASE_RULES,
    search_plants,
    get_plant_details,
    get_database_statistics
)

print("\n🌿 BOTANIQ KNOWLEDGE BASE TEST")
print("=" * 45)

stats = get_database_statistics()

print("Total plants:", stats["total_plants"])
print("Total symptoms:", stats["total_symptoms"])
print("Total diagnostic rules:", stats["total_rules"])

print("\nPlant categories:")

for category, count in stats["categories"].items():
    print(f"{category}: {count}")

print("\nTesting plant search:")

for query in ["ag", "apple", "tulsi", "mangifera"]:
    print(query, "->", search_plants(query)[:5])

print("\nTesting plant details:")

plant = get_plant_details("Mango")

if plant:
    print("Scientific name:", plant["scientific_name"])
    print("Category:", plant["category"])
    print("Description:", plant["description"])

print("\nTesting compatibility:")

print("PLANTS:", isinstance(PLANTS, dict))
print("SYMPTOMS:", isinstance(SYMPTOMS, dict))
print("DISEASE_RULES:", isinstance(DISEASE_RULES, list))

print("\n🌱 KNOWLEDGE BASE TEST COMPLETE")
