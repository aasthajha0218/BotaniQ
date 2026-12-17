
# ==========================================================
# BOTANIQ - PLANT SPECIFIC DISEASE KNOWLEDGE
# Version 1.0
# ==========================================================

# Each entry contains:
# plants, required_any, supporting, explanation, care

PLANT_DISEASES = [

    # ------------------------------------------------------
    # TOMATO
    # ------------------------------------------------------

    {
        "name": "Early Blight",
        "plants": ["Tomato"],
        "required_any": ["brown_spots"],
        "supporting": ["yellow_leaves", "leaf_fall"],
        "explanation": (
            "Early blight commonly causes brown leaf lesions, "
            "sometimes with concentric ring patterns and yellowing."
        ),
        "care": [
            "Remove severely affected leaves.",
            "Avoid overhead irrigation.",
            "Improve airflow between plants.",
            "Use disease-free planting material.",
            "Seek locally appropriate disease management advice."
        ]
    },

    {
        "name": "Late Blight",
        "plants": ["Tomato", "Potato"],
        "required_any": ["water_soaked_spots", "brown_spots"],
        "supporting": ["black_leaves", "yellow_leaves"],
        "explanation": (
            "Late blight can cause rapidly expanding water-soaked "
            "or dark lesions, particularly under cool and humid conditions."
        ),
        "care": [
            "Inspect the underside of affected leaves.",
            "Remove heavily infected plant material safely.",
            "Avoid wetting foliage.",
            "Improve airflow.",
            "Seek prompt local agricultural advice if spreading rapidly."
        ]
    },

    {
        "name": "Tomato Leaf Curl Disease",
        "plants": ["Tomato"],
        "required_any": ["leaf_curl", "deformed_leaves"],
        "supporting": ["yellow_leaves", "slow_growth"],
        "explanation": (
            "Leaf curling, distortion and stunted growth may be "
            "consistent with tomato leaf curl disease. Whitefly "
            "transmission is important, but other causes can look similar."
        ),
        "care": [
            "Inspect plants for whiteflies.",
            "Remove severely affected plants where disease is confirmed.",
            "Monitor nearby tomato plants.",
            "Use healthy seedlings.",
            "Follow local agricultural recommendations."
        ]
    },

    {
        "name": "Bacterial Wilt",
        "plants": ["Tomato", "Brinjal", "Chilli"],
        "required_any": ["wilting"],
        "supporting": ["yellow_leaves", "slow_growth"],
        "explanation": (
            "Sudden wilting despite adequate soil moisture can be "
            "associated with bacterial wilt. Confirmation requires "
            "additional examination."
        ),
        "care": [
            "Check whether the soil is excessively wet or dry.",
            "Inspect stems and roots.",
            "Remove confirmed infected plants appropriately.",
            "Clean tools between plants.",
            "Avoid moving contaminated soil."
        ]
    },

    # ------------------------------------------------------
    # POTATO
    # ------------------------------------------------------

    {
        "name": "Potato Early Blight",
        "plants": ["Potato"],
        "required_any": ["brown_spots"],
        "supporting": ["yellow_leaves", "leaf_fall"],
        "explanation": (
            "Brown leaf lesions, sometimes with concentric rings, "
            "may indicate early blight."
        ),
        "care": [
            "Remove affected plant debris.",
            "Maintain suitable plant spacing.",
            "Avoid prolonged leaf wetness.",
            "Use healthy seed tubers."
        ]
    },

    {
        "name": "Potato Common Scab",
        "plants": ["Potato"],
        "required_any": ["brown_spots"],
        "supporting": ["root_damage"],
        "explanation": (
            "Rough, corky lesions on potato tubers may indicate "
            "common scab. Leaf symptoms alone cannot establish this disease."
        ),
        "care": [
            "Inspect harvested tubers.",
            "Use healthy seed potatoes.",
            "Maintain appropriate soil moisture during tuber development.",
            "Follow local crop rotation recommendations."
        ]
    },

    # ------------------------------------------------------
    # RICE
    # ------------------------------------------------------

    {
        "name": "Rice Blast",
        "plants": ["Rice"],
        "required_any": ["brown_spots"],
        "supporting": ["yellow_leaves", "slow_growth"],
        "explanation": (
            "Rice blast can cause characteristic spindle-shaped "
            "leaf lesions with pale centres and darker margins. "
            "Visual confirmation of lesion shape is important."
        ),
        "care": [
            "Inspect leaves for spindle-shaped lesions.",
            "Use resistant varieties where available.",
            "Avoid excessive nitrogen application.",
            "Follow local agricultural disease-management guidance."
        ]
    },

    {
        "name": "Bacterial Leaf Blight",
        "plants": ["Rice"],
        "required_any": ["yellow_leaves", "brown_edges"],
        "supporting": ["leaf_wilting", "leaf_fall"],
        "explanation": (
            "Yellowing along leaf margins followed by drying "
            "can be associated with bacterial leaf blight."
        ),
        "care": [
            "Use healthy seed.",
            "Avoid excessive nitrogen fertilisation.",
            "Maintain field sanitation.",
            "Use resistant varieties where available."
        ]
    },

    {
        "name": "Rice Sheath Blight",
        "plants": ["Rice"],
        "required_any": ["brown_spots"],
        "supporting": ["yellow_leaves", "stem_weakness"],
        "explanation": (
            "Lesions on leaf sheaths near the waterline may "
            "indicate sheath blight."
        ),
        "care": [
            "Inspect lower leaf sheaths.",
            "Avoid excessive plant density.",
            "Manage nitrogen appropriately.",
            "Remove infected crop debris where suitable."
        ]
    },

    # ------------------------------------------------------
    # MANGO
    # ------------------------------------------------------

    {
        "name": "Mango Anthracnose",
        "plants": ["Mango"],
        "required_any": ["black_spots", "brown_spots"],
        "supporting": ["flower_drop", "fruit_drop"],
        "explanation": (
            "Anthracnose can cause dark lesions on mango leaves, "
            "flowers and fruits, particularly in humid conditions."
        ),
        "care": [
            "Remove affected fallen plant material.",
            "Improve canopy airflow.",
            "Avoid unnecessarily wetting foliage.",
            "Use appropriate orchard disease management."
        ]
    },

    {
        "name": "Mango Powdery Mildew",
        "plants": ["Mango"],
        "required_any": ["white_powder"],
        "supporting": ["flower_drop", "fruit_drop"],
        "explanation": (
            "Powdery fungal growth on mango flowers or young fruits "
            "may indicate powdery mildew."
        ),
        "care": [
            "Inspect flowering panicles.",
            "Monitor young fruits.",
            "Maintain orchard sanitation.",
            "Follow local recommendations for treatment."
        ]
    },

    {
        "name": "Mango Malformation",
        "plants": ["Mango"],
        "required_any": ["deformed_leaves"],
        "supporting": ["no_flowering", "slow_growth"],
        "explanation": (
            "Abnormal compact growth of shoots or malformed "
            "flower panicles may be associated with mango malformation."
        ),
        "care": [
            "Inspect shoots and flower panicles.",
            "Remove affected parts where recommended.",
            "Use healthy nursery planting material.",
            "Consult an agricultural specialist."
        ]
    },

    # ------------------------------------------------------
    # APPLE
    # ------------------------------------------------------

    {
        "name": "Apple Scab",
        "plants": ["Apple"],
        "required_any": ["brown_spots", "black_spots"],
        "supporting": ["yellow_leaves", "leaf_fall"],
        "explanation": (
            "Apple scab can cause olive-coloured to dark lesions "
            "on leaves and fruit, sometimes followed by leaf fall."
        ),
        "care": [
            "Remove fallen infected leaves.",
            "Improve orchard sanitation.",
            "Monitor new growth.",
            "Follow locally recommended disease management."
        ]
    },

    {
        "name": "Apple Powdery Mildew",
        "plants": ["Apple"],
        "required_any": ["white_powder"],
        "supporting": ["deformed_leaves", "slow_growth"],
        "explanation": (
            "White powdery growth on young apple shoots and leaves "
            "may indicate powdery mildew."
        ),
        "care": [
            "Inspect young shoots.",
            "Remove severely affected shoots where appropriate.",
            "Improve orchard management.",
            "Monitor new growth."
        ]
    },

    {
        "name": "Apple Fire Blight",
        "plants": ["Apple", "Pear"],
        "required_any": ["black_leaves", "wilting"],
        "supporting": ["stem_weakness", "brown_leaves"],
        "explanation": (
            "Blackened, wilted shoots that may appear scorched "
            "can be associated with fire blight. Laboratory or "
            "expert confirmation is important."
        ),
        "care": [
            "Inspect affected shoots.",
            "Avoid moving potentially infected plant material.",
            "Disinfect pruning tools appropriately.",
            "Seek local agricultural advice promptly."
        ]
    },

    # ------------------------------------------------------
    # CITRUS
    # ------------------------------------------------------

    {
        "name": "Citrus Canker",
        "plants": ["Lemon", "Sweet Orange", "Mandarin", "Mosambi"],
        "required_any": ["brown_spots"],
        "supporting": ["yellow_spots", "leaf_fall", "fruit_drop"],
        "explanation": (
            "Raised corky lesions with yellow halos on leaves "
            "or fruits may indicate citrus canker."
        ),
        "care": [
            "Inspect lesions for raised corky texture.",
            "Remove affected debris where appropriate.",
            "Avoid moving infected planting material.",
            "Seek local disease-management guidance."
        ]
    },

    {
        "name": "Citrus Greening",
        "plants": ["Lemon", "Sweet Orange", "Mandarin", "Mosambi"],
        "required_any": ["mottled_leaves"],
        "supporting": ["yellow_leaves", "slow_growth", "poor_fruiting"],
        "explanation": (
            "Uneven blotchy yellowing and poor fruit development "
            "may be associated with citrus greening. Confirmation "
            "requires specialist examination."
        ),
        "care": [
            "Inspect leaves for asymmetric blotchy mottling.",
            "Monitor for citrus psyllids.",
            "Use healthy nursery plants.",
            "Consult local agricultural authorities."
        ]
    },

    # ------------------------------------------------------
    # BANANA
    # ------------------------------------------------------

    {
        "name": "Banana Sigatoka Leaf Spot",
        "plants": ["Banana"],
        "required_any": ["brown_spots", "black_spots"],
        "supporting": ["yellow_leaves", "leaf_fall"],
        "explanation": (
            "Dark streaks or spots that develop into larger "
            "leaf lesions may indicate Sigatoka leaf disease."
        ),
        "care": [
            "Remove severely affected leaves where appropriate.",
            "Maintain plantation sanitation.",
            "Avoid excessive plant crowding.",
            "Follow local disease-management guidance."
        ]
    },

    {
        "name": "Banana Fusarium Wilt",
        "plants": ["Banana"],
        "required_any": ["yellow_leaves", "wilting"],
        "supporting": ["brown_leaves", "slow_growth"],
        "explanation": (
            "Yellowing, wilting and internal vascular discoloration "
            "may be associated with Fusarium wilt. Root and stem "
            "examination is needed."
        ),
        "care": [
            "Inspect the plant for internal vascular discoloration.",
            "Avoid moving contaminated soil or planting material.",
            "Use healthy planting material.",
            "Seek specialist confirmation."
        ]
    },

    # ------------------------------------------------------
    # CHILLI
    # ------------------------------------------------------

    {
        "name": "Chilli Anthracnose / Fruit Rot",
        "plants": ["Chilli"],
        "required_any": ["brown_spots", "black_spots"],
        "supporting": ["fruit_drop"],
        "explanation": (
            "Sunken dark lesions on chilli fruits may indicate "
            "anthracnose or fruit rot."
        ),
        "care": [
            "Remove infected fruits.",
            "Avoid prolonged fruit wetness.",
            "Maintain plant spacing.",
            "Use healthy seeds."
        ]
    },

    {
        "name": "Chilli Leaf Curl Disease",
        "plants": ["Chilli"],
        "required_any": ["leaf_curl", "deformed_leaves"],
        "supporting": ["yellow_leaves", "slow_growth"],
        "explanation": (
            "Curling, distortion and stunting may be associated "
            "with chilli leaf curl disease."
        ),
        "care": [
            "Inspect for whiteflies and other insect vectors.",
            "Use healthy seedlings.",
            "Monitor surrounding plants.",
            "Seek local agricultural advice."
        ]
    },

    # ------------------------------------------------------
    # BRINJAL
    # ------------------------------------------------------

    {
        "name": "Brinjal Little Leaf Disease",
        "plants": ["Brinjal"],
        "required_any": ["deformed_leaves"],
        "supporting": ["slow_growth", "no_flowering"],
        "explanation": (
            "Very small leaves, shortened internodes and bushy "
            "growth may indicate little leaf disease."
        ),
        "care": [
            "Inspect for leafhopper vectors.",
            "Remove confirmed affected plants where recommended.",
            "Use healthy seedlings.",
            "Monitor nearby plants."
        ]
    },

    # ------------------------------------------------------
    # GRAPES
    # ------------------------------------------------------

    {
        "name": "Grape Downy Mildew",
        "plants": ["Grapes"],
        "required_any": ["yellow_spots"],
        "supporting": ["white_powder", "brown_leaves"],
        "explanation": (
            "Yellowish oily leaf spots and white growth on "
            "leaf undersides may indicate downy mildew."
        ),
        "care": [
            "Inspect undersides of leaves.",
            "Improve vineyard airflow.",
            "Avoid prolonged leaf wetness.",
            "Seek locally appropriate disease management."
        ]
    },

    {
        "name": "Grape Powdery Mildew",
        "plants": ["Grapes"],
        "required_any": ["white_powder"],
        "supporting": ["deformed_leaves", "brown_spots"],
        "explanation": (
            "White powdery fungal growth on grape leaves or "
            "clusters may indicate powdery mildew."
        ),
        "care": [
            "Inspect leaves and fruit clusters.",
            "Improve canopy ventilation.",
            "Remove badly affected material where appropriate.",
            "Monitor fruit development."
        ]
    },

    # ------------------------------------------------------
    # ROSE
    # ------------------------------------------------------

    {
        "name": "Rose Black Spot",
        "plants": ["Rose"],
        "required_any": ["black_spots"],
        "supporting": ["yellow_leaves", "leaf_fall"],
        "explanation": (
            "Black circular leaf lesions with surrounding "
            "yellowing are characteristic of rose black spot."
        ),
        "care": [
            "Remove infected fallen leaves.",
            "Avoid wetting foliage.",
            "Improve airflow.",
            "Monitor new leaves."
        ]
    },

    {
        "name": "Rose Rust",
        "plants": ["Rose"],
        "required_any": ["brown_spots"],
        "supporting": ["yellow_leaves", "leaf_fall"],
        "explanation": (
            "Rust diseases commonly produce orange, yellow or "
            "brown powdery pustules, often on leaf undersides."
        ),
        "care": [
            "Inspect leaf undersides for rust-coloured pustules.",
            "Remove badly affected leaves.",
            "Improve airflow.",
            "Avoid unnecessary leaf wetness."
        ]
    },

    # ------------------------------------------------------
    # HIBISCUS
    # ------------------------------------------------------

    {
        "name": "Hibiscus Leaf Spot",
        "plants": ["Hibiscus"],
        "required_any": ["brown_spots", "black_spots"],
        "supporting": ["yellow_leaves", "leaf_fall"],
        "explanation": (
            "Leaf spots and yellowing may indicate a leaf disease "
            "or environmental damage."
        ),
        "care": [
            "Inspect affected foliage.",
            "Remove fallen leaves.",
            "Avoid unnecessary overhead watering.",
            "Improve airflow."
        ]
    },

    # ------------------------------------------------------
    # MANGO AND OTHER FRUITS
    # ------------------------------------------------------

    {
        "name": "Papaya Ringspot Disease",
        "plants": ["Papaya"],
        "required_any": ["mottled_leaves"],
        "supporting": ["leaf_curl", "deformed_leaves", "slow_growth"],
        "explanation": (
            "Mosaic or mottled foliage and characteristic ring "
            "markings on papaya fruits may indicate papaya ringspot virus."
        ),
        "care": [
            "Inspect fruits for ring-shaped markings.",
            "Use healthy planting material.",
            "Monitor aphid vectors.",
            "Remove confirmed infected plants according to local guidance."
        ]
    },

    {
        "name": "Guava Anthracnose",
        "plants": ["Guava"],
        "required_any": ["black_spots", "brown_spots"],
        "supporting": ["fruit_drop", "leaf_fall"],
        "explanation": (
            "Dark lesions on guava fruits and leaves may be "
            "associated with anthracnose."
        ),
        "care": [
            "Remove affected fallen fruits.",
            "Improve canopy airflow.",
            "Avoid excessive foliage wetness.",
            "Monitor developing fruits."
        ]
    },

    {
        "name": "Pomegranate Bacterial Blight",
        "plants": ["Pomegranate"],
        "required_any": ["black_spots", "brown_spots"],
        "supporting": ["yellow_leaves", "fruit_drop"],
        "explanation": (
            "Dark lesions on leaves and fruits may be consistent "
            "with bacterial blight, but other diseases can look similar."
        ),
        "care": [
            "Inspect fruit and leaf lesions.",
            "Remove infected fallen material.",
            "Avoid moving contaminated plant material.",
            "Seek agricultural confirmation."
        ]
    },

    # ------------------------------------------------------
    # COMMON ORNAMENTAL PLANTS
    # ------------------------------------------------------

    {
        "name": "Marigold Leaf Spot",
        "plants": ["Marigold"],
        "required_any": ["brown_spots"],
        "supporting": ["yellow_leaves", "leaf_fall"],
        "explanation": (
            "Brown leaf lesions with yellowing may be associated "
            "with leaf spot diseases."
        ),
        "care": [
            "Remove affected leaves.",
            "Avoid excessive foliage wetness.",
            "Improve plant spacing.",
            "Monitor new growth."
        ]
    },

    {
        "name": "Chrysanthemum Rust",
        "plants": ["Chrysanthemum"],
        "required_any": ["brown_spots"],
        "supporting": ["yellow_leaves", "leaf_fall"],
        "explanation": (
            "Rust may produce raised pustules and discoloured "
            "spots, especially on leaf undersides."
        ),
        "care": [
            "Inspect leaf undersides.",
            "Remove badly affected leaves.",
            "Avoid crowding.",
            "Maintain good airflow."
        ]
    },

    # ------------------------------------------------------
    # INDOOR PLANTS
    # ------------------------------------------------------

    {
        "name": "Money Plant Root Stress",
        "plants": ["Money Plant"],
        "required_any": ["yellow_leaves", "wilting"],
        "supporting": ["wet_soil", "root_rot", "slow_growth"],
        "explanation": (
            "Yellowing or wilting in money plants can be associated "
            "with root stress, excess moisture or unsuitable light."
        ),
        "care": [
            "Check soil moisture.",
            "Inspect roots if symptoms persist.",
            "Provide indirect light appropriate to the plant.",
            "Ensure good drainage."
        ]
    },

    {
        "name": "Snake Plant Root Rot",
        "plants": ["Snake Plant"],
        "required_any": ["root_rot", "stem_rot"],
        "supporting": ["wet_soil", "yellow_leaves"],
        "explanation": (
            "Soft, rotting leaf bases or roots may indicate "
            "excess-moisture-related decay."
        ),
        "care": [
            "Inspect the base and roots.",
            "Remove decayed tissue where appropriate.",
            "Use a well-draining succulent medium.",
            "Avoid frequent watering."
        ]
    },

    # ------------------------------------------------------
    # SUCCULENTS
    # ------------------------------------------------------

    {
        "name": "Succulent Overwatering Damage",
        "plants": ["Agave", "Aloe Vera", "Jade Plant", "Echeveria",
                   "Haworthia", "Kalanchoe"],
        "required_any": ["wet_soil", "root_rot"],
        "supporting": ["yellow_leaves", "wilting", "stem_rot"],
        "explanation": (
            "Excessively wet growing medium and soft or rotting "
            "tissue may indicate moisture-related succulent damage."
        ),
        "care": [
            "Check drainage immediately.",
            "Inspect roots and stem bases.",
            "Remove decayed material where appropriate.",
            "Use a suitable free-draining medium.",
            "Water according to the species and growing conditions."
        ]
    },

    {
        "name": "Succulent Sunburn",
        "plants": ["Agave", "Aloe Vera", "Jade Plant", "Echeveria"],
        "required_any": ["leaf_burn", "brown_leaves"],
        "supporting": ["brown_edges"],
        "explanation": (
            "Scorched or bleached patches after sudden intense "
            "sun exposure may indicate sunburn."
        ),
        "care": [
            "Check recent changes in sun exposure.",
            "Gradually acclimatise plants to stronger sunlight.",
            "Protect sensitive species from extreme afternoon heat.",
            "Avoid unnecessary watering changes."
        ]
    },

]


# ==========================================================
# DATABASE FUNCTIONS
# ==========================================================

def get_diseases_for_plant(plant_name):

    """Return disease entries associated with a plant."""

    requested = str(plant_name).strip().casefold()

    return [
        disease
        for disease in PLANT_DISEASES
        if any(
            plant.casefold() == requested
            for plant in disease["plants"]
        )
    ]


def get_disease_statistics():

    """Return disease database statistics."""

    plant_coverage = {}

    for disease in PLANT_DISEASES:
        for plant in disease["plants"]:
            plant_coverage[plant] = (
                plant_coverage.get(plant, 0) + 1
            )

    return {
        "total_disease_patterns": len(PLANT_DISEASES),
        "plants_covered": len(plant_coverage),
        "plant_coverage": plant_coverage
    }


# ==========================================================
# END OF DISEASE KNOWLEDGE BASE
# ==========================================================
