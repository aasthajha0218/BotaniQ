
# ============================================================
# BOTANIQ - ADVANCED SYMPTOM INTELLIGENCE DATABASE
# Version 1.0
# Designed for common plants in mainland India
# ============================================================

SYMPTOM_CATALOG = {

    # --------------------------------------------------------
    # 1. LEAF COLOUR CHANGES
    # --------------------------------------------------------

    "Leaf Colour Changes": {

        "yellow_leaves": {
            "label": "Yellowing leaves",
            "description": "Leaves are turning yellow.",
            "category": "leaf"
        },

        "pale_leaves": {
            "label": "Pale or faded leaves",
            "description": "Leaves have lost their normal green colour.",
            "category": "leaf"
        },

        "yellow_veins": {
            "label": "Yellow leaf veins",
            "description": "Veins or areas between veins are yellow.",
            "category": "leaf"
        },

        "mottled_leaves": {
            "label": "Mottled or mosaic-patterned leaves",
            "description": "Leaves show irregular light and dark patches.",
            "category": "leaf"
        },

        "purple_leaves": {
            "label": "Purple or reddish leaves",
            "description": "Leaves develop unusual purple or reddish colouring.",
            "category": "leaf"
        },

        "black_leaves": {
            "label": "Blackened leaves",
            "description": "Leaf tissue becomes dark or black.",
            "category": "leaf"
        },

        "bronze_leaves": {
            "label": "Bronzed leaves",
            "description": "Leaves develop a bronze or copper appearance.",
            "category": "leaf"
        }
    },

    # --------------------------------------------------------
    # 2. LEAF SPOTS AND DAMAGE
    # --------------------------------------------------------

    "Leaf Spots and Physical Damage": {

        "brown_spots": {
            "label": "Brown spots on leaves",
            "description": "Brown patches or spots appear on foliage.",
            "category": "leaf"
        },

        "black_spots": {
            "label": "Black spots on leaves",
            "description": "Dark or black lesions appear on leaves.",
            "category": "leaf"
        },

        "yellow_spots": {
            "label": "Yellow spots on leaves",
            "description": "Small yellow spots appear on foliage.",
            "category": "leaf"
        },

        "water_soaked_spots": {
            "label": "Water-soaked leaf lesions",
            "description": "Affected tissue appears wet or translucent.",
            "category": "leaf"
        },

        "white_powder": {
            "label": "White powdery coating",
            "description": "White powder-like material appears on leaves.",
            "category": "leaf"
        },

        "holes_in_leaves": {
            "label": "Holes in leaves",
            "description": "Leaves have irregular holes or missing sections.",
            "category": "leaf"
        },

        "chewed_leaves": {
            "label": "Chewed leaf edges",
            "description": "Leaf edges appear eaten or damaged.",
            "category": "leaf"
        },

        "leaf_burn": {
            "label": "Scorched or burnt leaves",
            "description": "Leaves develop dry, burnt-looking patches.",
            "category": "leaf"
        },

        "brown_edges": {
            "label": "Brown or crispy leaf edges",
            "description": "Leaf margins become dry and brown.",
            "category": "leaf"
        },

        "silver_streaks": {
            "label": "Silvery streaks on leaves",
            "description": "Leaves show silvery feeding marks.",
            "category": "leaf"
        },

        "orange_pustules": {
            "label": "Orange or rust-coloured pustules",
            "description": "Raised orange or rust-coloured spots appear.",
            "category": "leaf"
        }
    },

    # --------------------------------------------------------
    # 3. LEAF SHAPE AND GROWTH
    # --------------------------------------------------------

    "Leaf Shape and Growth": {

        "leaf_curl": {
            "label": "Curled leaves",
            "description": "Leaves curl inward or outward.",
            "category": "growth"
        },

        "deformed_leaves": {
            "label": "Deformed or distorted leaves",
            "description": "New leaves develop unusual shapes.",
            "category": "growth"
        },

        "small_leaves": {
            "label": "Unusually small leaves",
            "description": "New foliage is smaller than expected.",
            "category": "growth"
        },

        "drooping_leaves": {
            "label": "Drooping leaves",
            "description": "Leaves hang down abnormally.",
            "category": "growth"
        },

        "wilting": {
            "label": "Wilting plant",
            "description": "The plant loses firmness and appears limp.",
            "category": "growth"
        },

        "leaf_fall": {
            "label": "Premature leaf fall",
            "description": "Leaves fall earlier than expected.",
            "category": "growth"
        },

        "slow_growth": {
            "label": "Slow or stunted growth",
            "description": "The plant grows more slowly than expected.",
            "category": "growth"
        },

        "leggy_growth": {
            "label": "Long, weak or stretched growth",
            "description": "Stems become unusually long and thin.",
            "category": "growth"
        },

        "rosette_growth": {
            "label": "Abnormally compact or clustered growth",
            "description": "Leaves form unusual dense clusters.",
            "category": "growth"
        }
    },

    # --------------------------------------------------------
    # 4. INSECT AND PEST EVIDENCE
    # --------------------------------------------------------

    "Pest and Insect Evidence": {

        "aphids": {
            "label": "Small aphid-like insects",
            "description": "Clusters of small soft-bodied insects on shoots.",
            "category": "pest"
        },

        "mealybugs": {
            "label": "White cotton-like insects",
            "description": "White cottony clusters on stems or leaves.",
            "category": "pest"
        },

        "whiteflies": {
            "label": "Tiny white flying insects",
            "description": "Small white insects fly from disturbed foliage.",
            "category": "pest"
        },

        "spider_mites": {
            "label": "Tiny mites on leaf undersides",
            "description": "Very small moving dots on leaves, sometimes with webbing.",
            "category": "pest"
        },

        "thrips": {
            "label": "Slender insects or thrips",
            "description": "Tiny narrow insects on flowers or foliage.",
            "category": "pest"
        },

        "scale_insects": {
            "label": "Small scale-like insects",
            "description": "Fixed bumps attached to stems or leaf surfaces.",
            "category": "pest"
        },

        "caterpillars": {
            "label": "Visible caterpillars",
            "description": "Larvae feeding on leaves or stems.",
            "category": "pest"
        },

        "ants": {
            "label": "Ant activity around the plant",
            "description": "Ants frequently move around stems or foliage.",
            "category": "pest"
        },

        "webbing": {
            "label": "Fine webbing on leaves",
            "description": "Fine silk-like threads appear between leaves.",
            "category": "pest"
        },

        "sticky_leaves": {
            "label": "Sticky leaf surfaces",
            "description": "Leaves have a sticky coating or residue.",
            "category": "pest"
        },

        "insect_eggs": {
            "label": "Visible insect eggs",
            "description": "Small eggs appear on leaf undersides or stems.",
            "category": "pest"
        },

        "stem_boring": {
            "label": "Holes in stems or branches",
            "description": "Small holes or tunnels appear in stems.",
            "category": "pest"
        }
    },

    # --------------------------------------------------------
    # 5. ROOT AND STEM PROBLEMS
    # --------------------------------------------------------

    "Root and Stem Problems": {

        "root_rot": {
            "label": "Dark, soft or rotting roots",
            "description": "Roots appear mushy, dark or decayed.",
            "category": "root"
        },

        "stem_rot": {
            "label": "Soft or rotting stem",
            "description": "Stem tissue becomes soft or decayed.",
            "category": "root"
        },

        "stem_weakness": {
            "label": "Weak or collapsing stem",
            "description": "Stem loses strength or bends abnormally.",
            "category": "root"
        },

        "bad_soil_smell": {
            "label": "Unpleasant smell from soil",
            "description": "Growing medium has a foul or rotten smell.",
            "category": "root"
        },

        "root_damage": {
            "label": "Visible root damage",
            "description": "Roots appear broken, damaged or unhealthy.",
            "category": "root"
        },

        "poor_drainage": {
            "label": "Poor soil drainage",
            "description": "Water remains in the growing medium for too long.",
            "category": "root"
        }
    },

    # --------------------------------------------------------
    # 6. SOIL AND WATER CONDITIONS
    # --------------------------------------------------------

    "Soil and Water Conditions": {

        "wet_soil": {
            "label": "Persistently wet soil",
            "description": "Soil remains excessively wet.",
            "category": "environment"
        },

        "dry_soil": {
            "label": "Very dry soil",
            "description": "Soil is dry even below the surface.",
            "category": "environment"
        },

        "slow_drying_soil": {
            "label": "Soil dries very slowly",
            "description": "Growing medium remains moist for unusually long periods.",
            "category": "environment"
        },

        "salt_deposits": {
            "label": "White deposits on soil",
            "description": "White mineral-like deposits appear on the soil surface.",
            "category": "environment"
        },

        "waterlogging": {
            "label": "Standing water around roots",
            "description": "Water accumulates around the root zone.",
            "category": "environment"
        }
    },

    # --------------------------------------------------------
    # 7. FLOWERING AND FRUITING
    # --------------------------------------------------------

    "Flowering and Fruiting Problems": {

        "flower_drop": {
            "label": "Flowers falling prematurely",
            "description": "Flowers drop before normal development.",
            "category": "flower"
        },

        "no_flowering": {
            "label": "No flowering",
            "description": "The plant is not producing expected flowers.",
            "category": "flower"
        },

        "fruit_drop": {
            "label": "Premature fruit drop",
            "description": "Young or developing fruits fall prematurely.",
            "category": "fruit"
        },

        "poor_fruiting": {
            "label": "Poor fruit development",
            "description": "Fruits are small, malformed or poorly developed.",
            "category": "fruit"
        },

        "fruit_rot": {
            "label": "Rotting fruit",
            "description": "Fruit develops soft or decaying patches.",
            "category": "fruit"
        },

        "deformed_fruits": {
            "label": "Deformed fruits",
            "description": "Fruits develop unusual shapes or markings.",
            "category": "fruit"
        }
    }

}


# ============================================================
# DATABASE FUNCTIONS
# ============================================================

def get_all_symptoms():

    """Return every symptom as a flat dictionary."""

    result = {}

    for group, symptoms in SYMPTOM_CATALOG.items():
        for key, details in symptoms.items():
            result[key] = {
                **details,
                "group": group
            }

    return result


def get_symptoms_by_category(category):

    """Return symptoms belonging to one category."""

    category = category.casefold()

    return {
        key: details
        for key, details in get_all_symptoms().items()
        if details["category"].casefold() == category
    }


def search_symptoms(query):

    """Search symptoms using partial text matching."""

    query = str(query or "").strip().casefold()

    if not query:
        return []

    matches = []

    for key, details in get_all_symptoms().items():

        searchable = (
            key + " " +
            details["label"] + " " +
            details["description"]
        ).casefold()

        if query in searchable:
            matches.append({
                "key": key,
                **details
            })

    return matches


def get_symptom_statistics():

    """Return symptom database statistics."""

    all_symptoms = get_all_symptoms()

    category_counts = {}

    for symptom in all_symptoms.values():

        category = symptom["category"]

        category_counts[category] = (
            category_counts.get(category, 0) + 1
        )

    return {
        "total_symptoms": len(all_symptoms),
        "total_groups": len(SYMPTOM_CATALOG),
        "category_counts": category_counts
    }


# ============================================================
# END OF SYMPTOM INTELLIGENCE DATABASE
# ============================================================
