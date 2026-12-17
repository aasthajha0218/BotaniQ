
from symptom_catalog import (
    SYMPTOM_CATALOG,
    get_all_symptoms,
    get_symptoms_by_category,
    search_symptoms,
    get_symptom_statistics
)

print("\n" + "=" * 55)
print("       BOTANIQ SYMPTOM INTELLIGENCE TEST")
print("=" * 55)

# Test 1: Total symptoms

all_symptoms = get_all_symptoms()

print("\nTotal symptoms:", len(all_symptoms))

assert len(all_symptoms) > 50


# Test 2: Check symptom groups

print("\nSymptom groups:")

for group, symptoms in SYMPTOM_CATALOG.items():
    print(f"{group}: {len(symptoms)} symptoms")


# Test 3: Pest category

pests = get_symptoms_by_category("pest")

print("\nPest symptoms:", len(pests))

assert "aphids" in pests
assert "mealybugs" in pests
assert "spider_mites" in pests


# Test 4: Partial search

print("\nSearching for 'white':")

results = search_symptoms("white")

for result in results:
    print(result["label"])


assert len(results) > 0


# Test 5: Search for leaf spots

print("\nSearching for 'spots':")

results = search_symptoms("spots")

for result in results:
    print(result["label"])


# Test 6: Database statistics

print("\nDatabase statistics:")

print(get_symptom_statistics())


# Test 7: Validate every entry

for group, symptoms in SYMPTOM_CATALOG.items():

    for key, details in symptoms.items():

        assert "label" in details
        assert "description" in details
        assert "category" in details


print("\n" + "=" * 55)
print("ALL SYMPTOM TESTS PASSED!")
print("=" * 55)
