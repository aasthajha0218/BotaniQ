
"""
BotaniQ - Plant Care Intelligence System
Phase 1

Features:
- Searchable plant database
- Plant-specific care information
- Watering, sunlight and soil guidance
- Fertilizer recommendations
- Pruning and propagation
- Indian seasonal care
- General guidance for plants not yet listed
"""

import streamlit as st


# ==========================================================
# PLANT CARE DATABASE
# ==========================================================

PLANT_CARE_DATABASE = {

    "Aloe Vera": {
        "category": "Succulent",
        "scientific_name": "Aloe vera",
        "watering": "Water only when the soil has dried out completely. Reduce watering during winter.",
        "sunlight": "Bright indirect light to several hours of gentle direct sunlight.",
        "soil": "Well-draining sandy or cactus soil. Avoid waterlogged soil.",
        "temperature": "18–35°C",
        "humidity": "Low to moderate humidity.",
        "fertilizer": "Use a diluted succulent fertilizer once or twice during the growing season.",
        "pruning": "Remove dry, damaged or dead outer leaves using clean scissors.",
        "propagation": "Separate healthy offsets growing around the mother plant.",
        "summer": "Protect from extreme afternoon heat and check soil dryness before watering.",
        "monsoon": "Keep under shelter during prolonged rainfall. Ensure excellent drainage.",
        "winter": "Reduce watering and protect from cold conditions.",
        "problems": "Root rot, soft leaves, brown tips and sunburn."
    },

    "Agave": {
        "category": "Succulent",
        "scientific_name": "Agave spp.",
        "watering": "Water deeply but infrequently after the soil dries.",
        "sunlight": "Full sunlight to bright light.",
        "soil": "Sandy, gritty, extremely well-draining soil.",
        "temperature": "20–35°C",
        "humidity": "Low humidity preferred.",
        "fertilizer": "Light application of balanced succulent fertilizer during active growth.",
        "pruning": "Remove dead lower leaves carefully. Avoid damaging the growing centre.",
        "propagation": "Separate offsets or pups from the parent plant.",
        "summer": "Ensure drainage and protect newly planted specimens from extreme heat.",
        "monsoon": "Prevent water accumulation around roots.",
        "winter": "Water sparingly when growth slows.",
        "problems": "Root rot, scale insects and leaf damage."
    },

    "Amaranth": {
        "category": "Vegetable",
        "scientific_name": "Amaranthus spp.",
        "watering": "Maintain consistently moist soil without waterlogging.",
        "sunlight": "Full sunlight, preferably 5–7 hours daily.",
        "soil": "Fertile, loose soil enriched with organic matter.",
        "temperature": "20–35°C",
        "humidity": "Moderate humidity.",
        "fertilizer": "Apply compost or well-decomposed organic manure.",
        "pruning": "Harvest tender leaves regularly to encourage branching.",
        "propagation": "Grow from seeds.",
        "summer": "Water regularly, particularly during hot weather.",
        "monsoon": "Ensure drainage and watch for leaf diseases.",
        "winter": "Adjust watering according to growth and temperature.",
        "problems": "Leaf miners, aphids, leaf spots and nutrient deficiencies."
    },

    "Apple": {
        "category": "Fruit Tree",
        "scientific_name": "Malus domestica",
        "watering": "Water deeply during establishment and fruit development. Avoid waterlogging.",
        "sunlight": "Full sunlight, ideally 6–8 hours daily.",
        "soil": "Deep, fertile, well-draining loamy soil.",
        "temperature": "Variety-dependent; many cultivars require winter chilling.",
        "humidity": "Moderate humidity with good air circulation.",
        "fertilizer": "Use soil-test-based orchard fertilizer and organic matter.",
        "pruning": "Prune during dormancy to remove dead, diseased and crossing branches.",
        "propagation": "Usually propagated through grafting or budding.",
        "summer": "Maintain soil moisture and mulch around the root zone.",
        "monsoon": "Improve drainage and monitor fungal diseases.",
        "winter": "Manage dormant-season pruning according to the local climate.",
        "problems": "Scab, powdery mildew, aphids and fruit rot."
    },

    "Areca Palm": {
        "category": "Indoor Plant",
        "scientific_name": "Dypsis lutescens",
        "watering": "Water when the upper soil layer begins to dry. Avoid standing water.",
        "sunlight": "Bright indirect sunlight.",
        "soil": "Rich, well-draining potting mix.",
        "temperature": "18–32°C",
        "humidity": "Moderate to high humidity.",
        "fertilizer": "Balanced palm fertilizer during active growth.",
        "pruning": "Remove completely brown or dead fronds.",
        "propagation": "Division of established clumps.",
        "summer": "Maintain humidity and avoid harsh afternoon sunlight.",
        "monsoon": "Avoid overwatering and ensure drainage.",
        "winter": "Keep away from cold drafts.",
        "problems": "Spider mites, brown tips and root rot."
    },

    "Basil": {
        "category": "Herb",
        "scientific_name": "Ocimum basilicum",
        "watering": "Water when the top layer of soil begins to dry.",
        "sunlight": "At least 4–6 hours of sunlight.",
        "soil": "Fertile, loose and well-draining soil.",
        "temperature": "20–32°C",
        "humidity": "Moderate humidity.",
        "fertilizer": "Light organic compost applications.",
        "pruning": "Pinch growing tips and remove flower spikes to encourage leaf growth.",
        "propagation": "Seeds or stem cuttings.",
        "summer": "Water consistently and provide protection from severe afternoon heat.",
        "monsoon": "Maintain airflow and avoid wet foliage for prolonged periods.",
        "winter": "Protect from cold temperatures.",
        "problems": "Downy mildew, aphids and leaf spots."
    },

    "Bougainvillea": {
        "category": "Flowering Plant",
        "scientific_name": "Bougainvillea spp.",
        "watering": "Allow soil to dry partially between watering sessions.",
        "sunlight": "Full sunlight, preferably 6 or more hours.",
        "soil": "Well-draining soil with moderate fertility.",
        "temperature": "18–35°C",
        "humidity": "Low to moderate humidity.",
        "fertilizer": "Use a balanced flowering-plant fertilizer without excessive nitrogen.",
        "pruning": "Prune after flowering to maintain shape and encourage new growth.",
        "propagation": "Semi-hardwood stem cuttings.",
        "summer": "Water deeply when needed and provide full sunlight.",
        "monsoon": "Ensure drainage and reduce watering during prolonged rain.",
        "winter": "Protect from frost and avoid excessive irrigation.",
        "problems": "Mealybugs, aphids, root rot and poor flowering."
    },

    "Chilli": {
        "category": "Vegetable",
        "scientific_name": "Capsicum annuum",
        "watering": "Maintain evenly moist soil without waterlogging.",
        "sunlight": "6–8 hours of direct sunlight.",
        "soil": "Fertile, well-draining loamy soil.",
        "temperature": "20–32°C",
        "humidity": "Moderate humidity.",
        "fertilizer": "Balanced vegetable fertilizer with appropriate potassium during fruiting.",
        "pruning": "Remove damaged branches and maintain airflow.",
        "propagation": "Seeds.",
        "summer": "Protect plants from severe heat stress and maintain moisture.",
        "monsoon": "Monitor fungal diseases and ensure drainage.",
        "winter": "Protect from cold conditions and adjust irrigation.",
        "problems": "Leaf curl, aphids, thrips, fruit rot and blossom drop."
    },

    "Coconut": {
        "category": "Tree",
        "scientific_name": "Cocos nucifera",
        "watering": "Requires regular moisture, particularly during dry periods and establishment.",
        "sunlight": "Full sunlight.",
        "soil": "Deep, well-draining sandy or loamy soil.",
        "temperature": "25–35°C",
        "humidity": "High humidity.",
        "fertilizer": "Use regionally recommended palm nutrition and organic manure.",
        "pruning": "Remove only dead or dangerous fronds using appropriate care.",
        "propagation": "Mature seed nuts.",
        "summer": "Maintain soil moisture and mulch around the root zone.",
        "monsoon": "Ensure adequate drainage.",
        "winter": "Monitor moisture, especially in drier regions.",
        "problems": "Rhinoceros beetle, red palm weevil and nutrient deficiencies."
    },

    "Coriander": {
        "category": "Herb",
        "scientific_name": "Coriandrum sativum",
        "watering": "Keep soil lightly and consistently moist.",
        "sunlight": "Gentle sunlight or partial sunlight in hot climates.",
        "soil": "Loose, fertile, well-draining soil.",
        "temperature": "15–27°C",
        "humidity": "Moderate humidity.",
        "fertilizer": "Compost before sowing; avoid excessive nitrogen.",
        "pruning": "Harvest outer leaves carefully.",
        "propagation": "Seeds.",
        "summer": "Grow in partial shade in very hot regions.",
        "monsoon": "Avoid overcrowding and waterlogging.",
        "winter": "Generally favourable for growing in many Indian regions.",
        "problems": "Bolting, powdery mildew, damping-off and leaf spots."
    },

    "Curry Leaf": {
        "category": "Herb",
        "scientific_name": "Murraya koenigii",
        "watering": "Water when the upper soil layer becomes dry.",
        "sunlight": "Full sunlight to partial sunlight.",
        "soil": "Fertile, well-draining loamy soil.",
        "temperature": "20–35°C",
        "humidity": "Moderate to high humidity.",
        "fertilizer": "Compost and balanced organic fertilizer during active growth.",
        "pruning": "Prune growing tips to encourage bushiness.",
        "propagation": "Seeds or stem cuttings.",
        "summer": "Water regularly without keeping soil saturated.",
        "monsoon": "Check drainage and monitor pests.",
        "winter": "Reduce watering and protect from cold conditions.",
        "problems": "Leaf miners, scale insects and leaf drop."
    },

    "Dracaena": {
        "category": "Indoor Plant",
        "scientific_name": "Dracaena spp.",
        "watering": "Allow the upper soil layer to dry before watering again.",
        "sunlight": "Bright indirect light.",
        "soil": "Loose, well-draining indoor potting mix.",
        "temperature": "18–30°C",
        "humidity": "Moderate humidity.",
        "fertilizer": "Diluted balanced houseplant fertilizer during growing season.",
        "pruning": "Remove dead leaves and trim overgrown stems when necessary.",
        "propagation": "Stem cuttings.",
        "summer": "Keep away from harsh afternoon sunlight.",
        "monsoon": "Avoid excessive watering.",
        "winter": "Protect from cold drafts.",
        "problems": "Brown leaf tips, root rot, scale and spider mites."
    },

    "Hibiscus": {
        "category": "Flowering Plant",
        "scientific_name": "Hibiscus rosa-sinensis",
        "watering": "Keep soil moderately moist. Avoid prolonged dryness and waterlogging.",
        "sunlight": "Approximately 5–6 hours of sunlight.",
        "soil": "Rich, fertile, well-draining soil.",
        "temperature": "18–32°C",
        "humidity": "Moderate to high humidity.",
        "fertilizer": "Balanced flowering fertilizer with appropriate potassium.",
        "pruning": "Prune lightly to encourage branching and flowering.",
        "propagation": "Semi-hardwood stem cuttings.",
        "summer": "Water regularly and protect from extreme heat.",
        "monsoon": "Watch for fungal diseases and ensure drainage.",
        "winter": "Protect from cold conditions and reduce watering.",
        "problems": "Aphids, whiteflies, mealybugs and leaf spots."
    },

    "Jasmine": {
        "category": "Flowering Plant",
        "scientific_name": "Jasminum spp.",
        "watering": "Water when the upper soil begins to dry.",
        "sunlight": "Full sunlight to partial sunlight depending on species.",
        "soil": "Fertile, well-draining soil.",
        "temperature": "18–32°C",
        "humidity": "Moderate humidity.",
        "fertilizer": "Balanced flowering-plant fertilizer during active growth.",
        "pruning": "Prune after flowering and remove dead branches.",
        "propagation": "Stem cuttings or layering depending on species.",
        "summer": "Maintain consistent soil moisture.",
        "monsoon": "Monitor fungal infections and maintain airflow.",
        "winter": "Adjust watering according to species and temperature.",
        "problems": "Bud drop, aphids, mites and powdery mildew."
    },

    "Lemon": {
        "category": "Fruit Tree",
        "scientific_name": "Citrus limon",
        "watering": "Water deeply when the upper soil begins to dry.",
        "sunlight": "Full sunlight, ideally 6–8 hours.",
        "soil": "Well-draining, slightly acidic to neutral soil.",
        "temperature": "20–32°C",
        "humidity": "Moderate humidity.",
        "fertilizer": "Citrus-specific fertilizer with micronutrients.",
        "pruning": "Remove dead, diseased and crossing branches.",
        "propagation": "Budding, grafting or air layering.",
        "summer": "Water consistently during fruit development.",
        "monsoon": "Ensure drainage and monitor citrus diseases.",
        "winter": "Protect from frost and avoid overwatering.",
        "problems": "Citrus leaf miner, canker, aphids and nutrient deficiencies."
    },

    "Mango": {
        "category": "Fruit Tree",
        "scientific_name": "Mangifera indica",
        "watering": "Young trees need regular watering. Mature trees require irrigation according to soil and rainfall.",
        "sunlight": "Full sunlight.",
        "soil": "Deep, well-draining loamy soil.",
        "temperature": "24–35°C",
        "humidity": "Moderate humidity with good airflow.",
        "fertilizer": "Age-appropriate orchard fertilizer and organic manure.",
        "pruning": "Remove dead and crossing branches after harvest where appropriate.",
        "propagation": "Grafting is commonly used.",
        "summer": "Maintain moisture during fruit development.",
        "monsoon": "Monitor anthracnose and ensure drainage.",
        "winter": "Avoid excessive nitrogen during flowering preparation.",
        "problems": "Powdery mildew, anthracnose, mango hopper and fruit fly."
    },

    "Money Plant": {
        "category": "Indoor Plant",
        "scientific_name": "Epipremnum aureum",
        "watering": "Water when the upper 2–5 cm of soil becomes dry.",
        "sunlight": "Bright indirect sunlight; tolerates lower light.",
        "soil": "Loose, airy and well-draining potting mix.",
        "temperature": "18–32°C",
        "humidity": "Moderate to high humidity.",
        "fertilizer": "Diluted balanced liquid fertilizer every 4–6 weeks during active growth.",
        "pruning": "Trim long vines and remove yellow or damaged leaves.",
        "propagation": "Stem cuttings containing at least one node.",
        "summer": "Keep away from intense afternoon sun and monitor soil moisture.",
        "monsoon": "Reduce watering if soil remains wet for longer.",
        "winter": "Reduce fertilizer and protect from cold drafts.",
        "problems": "Yellow leaves, root rot, brown tips and mealybugs."
    },

    "Mint": {
        "category": "Herb",
        "scientific_name": "Mentha spp.",
        "watering": "Keep soil consistently moist but not waterlogged.",
        "sunlight": "Morning sunlight and partial shade in hot climates.",
        "soil": "Moist, fertile, organic-rich soil.",
        "temperature": "15–30°C",
        "humidity": "Moderate to high humidity.",
        "fertilizer": "Organic compost during active growth.",
        "pruning": "Harvest regularly and pinch growing tips.",
        "propagation": "Stem cuttings or division.",
        "summer": "Provide partial shade and regular watering.",
        "monsoon": "Ensure drainage and prevent fungal infections.",
        "winter": "Growth may slow; adjust watering.",
        "problems": "Rust, powdery mildew, aphids and spider mites."
    },

    "Neem": {
        "category": "Tree",
        "scientific_name": "Azadirachta indica",
        "watering": "Young plants need regular watering. Established trees tolerate dry periods.",
        "sunlight": "Full sunlight.",
        "soil": "Well-draining soil.",
        "temperature": "20–40°C",
        "humidity": "Low to moderate humidity.",
        "fertilizer": "Organic manure during establishment; generally low maintenance once mature.",
        "pruning": "Remove dead and damaged branches.",
        "propagation": "Fresh seeds.",
        "summer": "Water young trees during prolonged drought.",
        "monsoon": "Monitor drainage around young plants.",
        "winter": "Reduce irrigation according to rainfall and soil moisture.",
        "problems": "Scale insects, leaf spots and occasional fungal diseases."
    },

    "Orchid": {
        "category": "Flowering Plant",
        "scientific_name": "Orchidaceae",
        "watering": "Water according to orchid type and growing medium. Allow excess water to drain.",
        "sunlight": "Bright filtered light; requirements vary by species.",
        "soil": "Species-specific orchid medium, often bark, charcoal or sphagnum.",
        "temperature": "18–30°C depending on species.",
        "humidity": "Moderate to high humidity with good airflow.",
        "fertilizer": "Diluted orchid-specific fertilizer during active growth.",
        "pruning": "Remove dead roots and spent flower spikes according to orchid type.",
        "propagation": "Division, keikis or specialised propagation methods.",
        "summer": "Provide ventilation and protection from harsh sunlight.",
        "monsoon": "Prevent stagnant moisture and fungal infections.",
        "winter": "Adjust care to the orchid species and temperature.",
        "problems": "Root rot, scale, mealybugs and leaf spots."
    },

    "Papaya": {
        "category": "Fruit Tree",
        "scientific_name": "Carica papaya",
        "watering": "Maintain regular soil moisture without waterlogging.",
        "sunlight": "Full sunlight.",
        "soil": "Rich, well-draining loamy soil.",
        "temperature": "22–35°C",
        "humidity": "Moderate humidity.",
        "fertilizer": "Balanced fruit-crop fertilizer with appropriate potassium.",
        "pruning": "Remove dead leaves and damaged plant material.",
        "propagation": "Seeds.",
        "summer": "Irrigate regularly and mulch the root zone.",
        "monsoon": "Ensure excellent drainage to prevent root rot.",
        "winter": "Protect from cold and adjust watering.",
        "problems": "Papaya ringspot virus, root rot, mites and fruit fly."
    },

    "Peace Lily": {
        "category": "Indoor Plant",
        "scientific_name": "Spathiphyllum spp.",
        "watering": "Water when the upper soil layer begins to dry.",
        "sunlight": "Medium to bright indirect light.",
        "soil": "Moisture-retentive but well-draining potting mix.",
        "temperature": "18–30°C",
        "humidity": "Moderate to high humidity.",
        "fertilizer": "Diluted balanced houseplant fertilizer during active growth.",
        "pruning": "Remove yellow leaves and spent flower stalks.",
        "propagation": "Division of established plants.",
        "summer": "Maintain moisture and avoid harsh direct sunlight.",
        "monsoon": "Reduce watering if soil stays wet.",
        "winter": "Keep away from cold drafts.",
        "problems": "Brown tips, root rot, mealybugs and poor flowering."
    },

    "Rose": {
        "category": "Flowering Plant",
        "scientific_name": "Rosa spp.",
        "watering": "Water deeply at the base when the upper soil begins to dry.",
        "sunlight": "At least 5–6 hours of direct sunlight.",
        "soil": "Fertile, organic-rich, well-draining soil.",
        "temperature": "15–30°C",
        "humidity": "Moderate humidity with good airflow.",
        "fertilizer": "Balanced rose fertilizer and compost during active growth.",
        "pruning": "Remove dead, weak and crossing branches. Pruning timing depends on climate and rose type.",
        "propagation": "Stem cuttings or budding.",
        "summer": "Water regularly and mulch the root zone.",
        "monsoon": "Monitor black spot, rust and fungal diseases.",
        "winter": "Many Indian rose varieties flower well in cooler weather.",
        "problems": "Black spot, powdery mildew, aphids, thrips and spider mites."
    },

    "Snake Plant": {
        "category": "Indoor Plant",
        "scientific_name": "Dracaena trifasciata",
        "watering": "Allow soil to dry completely before watering again.",
        "sunlight": "Bright indirect light; tolerates lower light.",
        "soil": "Very well-draining succulent potting mix.",
        "temperature": "18–32°C",
        "humidity": "Low to moderate humidity.",
        "fertilizer": "Diluted succulent fertilizer occasionally during active growth.",
        "pruning": "Remove damaged leaves at the base.",
        "propagation": "Division or leaf cuttings.",
        "summer": "Avoid prolonged direct afternoon sun.",
        "monsoon": "Be especially careful about overwatering.",
        "winter": "Water less frequently.",
        "problems": "Root rot, soft leaves and mealybugs."
    },

    "Spider Plant": {
        "category": "Indoor Plant",
        "scientific_name": "Chlorophytum comosum",
        "watering": "Water when the upper soil begins to dry.",
        "sunlight": "Bright indirect light.",
        "soil": "Well-draining potting mix.",
        "temperature": "18–30°C",
        "humidity": "Moderate humidity.",
        "fertilizer": "Balanced diluted houseplant fertilizer.",
        "pruning": "Remove brown tips and dead leaves.",
        "propagation": "Plantlets or division.",
        "summer": "Protect from harsh direct sunlight.",
        "monsoon": "Avoid waterlogged soil.",
        "winter": "Reduce watering when growth slows.",
        "problems": "Brown leaf tips, root rot and spider mites."
    },

    "Tomato": {
        "category": "Vegetable",
        "scientific_name": "Solanum lycopersicum",
        "watering": "Maintain consistent soil moisture, particularly during flowering and fruit development.",
        "sunlight": "6–8 hours of direct sunlight.",
        "soil": "Fertile, well-draining loamy soil.",
        "temperature": "18–30°C",
        "humidity": "Moderate humidity with good airflow.",
        "fertilizer": "Balanced vegetable fertilizer; ensure adequate potassium during fruiting.",
        "pruning": "Remove diseased leaves and manage side shoots according to the variety.",
        "propagation": "Seeds.",
        "summer": "Protect from excessive heat and maintain consistent moisture.",
        "monsoon": "Watch for early blight, late blight and bacterial diseases.",
        "winter": "Often suitable for cultivation in many Indian regions.",
        "problems": "Leaf curl virus, blight, fruit cracking, blossom-end rot and whiteflies."
    },

    "Tulsi": {
        "category": "Herb",
        "scientific_name": "Ocimum tenuiflorum",
        "watering": "Water when the upper soil begins to dry. Avoid waterlogging.",
        "sunlight": "4–6 hours of sunlight or bright outdoor light.",
        "soil": "Well-draining soil enriched with compost.",
        "temperature": "20–35°C",
        "humidity": "Moderate humidity.",
        "fertilizer": "Organic compost periodically.",
        "pruning": "Pinch tips regularly and remove excessive flower spikes when leaf production is the priority.",
        "propagation": "Seeds or stem cuttings.",
        "summer": "Maintain moisture during hot weather.",
        "monsoon": "Ensure drainage and sufficient airflow.",
        "winter": "Protect from cold and reduce watering.",
        "problems": "Leaf spots, powdery mildew, aphids and leaf drop."
    },

    "ZZ Plant": {
        "category": "Indoor Plant",
        "scientific_name": "Zamioculcas zamiifolia",
        "watering": "Allow soil to dry almost completely before watering.",
        "sunlight": "Low to bright indirect light.",
        "soil": "Well-draining, airy potting mix.",
        "temperature": "18–30°C",
        "humidity": "Average indoor humidity.",
        "fertilizer": "Diluted balanced fertilizer occasionally during growing season.",
        "pruning": "Remove yellow or damaged stems at soil level.",
        "propagation": "Division or leaf propagation.",
        "summer": "Avoid excessive heat and direct harsh sunlight.",
        "monsoon": "Reduce watering when humidity and rainfall are high.",
        "winter": "Water sparingly.",
        "problems": "Root and rhizome rot, yellow leaves and scale insects."
    }
}


# ==========================================================
# GENERAL CARE GUIDANCE FOR UNLISTED PLANTS
# ==========================================================

GENERAL_CARE = {
    "category": "General Plant",
    "scientific_name": "Not yet identified",
    "watering": "Check soil moisture before watering. Requirements depend on species, pot size, weather and growth stage.",
    "sunlight": "Observe the plant's natural habitat and species requirements. Avoid sudden changes in light exposure.",
    "soil": "Use an appropriate, well-draining growing medium.",
    "temperature": "Temperature requirements vary considerably between species.",
    "humidity": "Match humidity to the plant's natural growing environment.",
    "fertilizer": "Use a suitable balanced fertilizer at the recommended dilution. Avoid over-fertilizing.",
    "pruning": "Remove dead or diseased material using clean tools.",
    "propagation": "Propagation depends on the plant species.",
    "summer": "Monitor soil moisture and protect sensitive plants from excessive heat.",
    "monsoon": "Check drainage and monitor fungal infections and pests.",
    "winter": "Adjust watering and protect temperature-sensitive plants.",
    "problems": "Check for pests, nutrient deficiencies, environmental stress and root problems."
}


# ==========================================================
# CARE GUIDE DISPLAY
# ==========================================================

def display_care_section(title, content, icon):
    st.markdown(
        f"""
        <div class="care-section">
            <div class="care-section-title">
                {icon} {title}
            </div>
            <div class="care-section-content">
                {content}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================================
# MAIN PLANT CARE MODULE
# ==========================================================

def render_plant_care(plant_names=None):

    st.markdown(
        """
        <style>
        .care-hero {
            background: linear-gradient(120deg, #173d2c, #356b48);
            padding: 30px;
            border-radius: 16px;
            color: white;
            margin-bottom: 24px;
        }

        .care-hero h2 {
            color: white;
            font-size: 30px;
            margin-bottom: 8px;
        }

        .care-hero p {
            color: #e2f0e4;
            font-size: 15px;
        }

        .care-section {
            background: rgba(110, 150, 100, 0.07);
            border: 1px solid rgba(100, 130, 100, 0.2);
            border-radius: 12px;
            padding: 17px;
            margin-bottom: 12px;
            min-height: 115px;
        }

        .care-section-title {
            font-weight: 700;
            color: #28563d;
            font-size: 16px;
            margin-bottom: 10px;
        }

        .care-section-content {
            line-height: 1.65;
            font-size: 14px;
        }

        .care-badge {
            display: inline-block;
            background: #e4efdf;
            color: #28563d;
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 12px;
            margin: 4px 0;
        }
        </style>

        <div class="care-hero">
            <h2>🌿 Plant Care Intelligence</h2>
            <p>
                Discover the right way to grow, nourish and
                maintain your plants throughout the year.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Combine built-in and existing application plant names.
    available_plants = set(PLANT_CARE_DATABASE.keys())

    if plant_names:
        available_plants.update(
            str(name).strip()
            for name in plant_names
            if str(name).strip()
        )

    available_plants = sorted(available_plants)

    st.subheader("Find your plant")

    selected_plant = st.selectbox(
        "Search or select a plant",
        options=available_plants,
        index=None,
        placeholder="Start typing a plant name...",
        key="botaniq_care_plant_search"
    )

    if not selected_plant:
        st.info(
            "Select a plant to explore its complete care guide."
        )

        st.caption(
            f"{len(available_plants)} plant names currently available."
        )

        return

    # Retrieve plant-specific information.
    plant = PLANT_CARE_DATABASE.get(
        selected_plant,
        GENERAL_CARE
    )

    if selected_plant not in PLANT_CARE_DATABASE:
        st.warning(
            "This plant is not yet included in our detailed "
            "care database. General care guidance is displayed "
            "instead. Verify species-specific requirements "
            "before applying recommendations."
        )

    st.divider()

    st.title(f"🌱 {selected_plant}")

    st.caption(
        f"Scientific name: {plant['scientific_name']}"
    )

    st.markdown(
        f'<span class="care-badge">{plant["category"]}</span>',
        unsafe_allow_html=True
    )

    # ======================================================
    # BASIC CARE
    # ======================================================

    st.subheader("Essential Growing Requirements")

    col1, col2 = st.columns(2)

    with col1:
        display_care_section(
            "Watering",
            plant["watering"],
            "💧"
        )

        display_care_section(
            "Sunlight",
            plant["sunlight"],
            "☀️"
        )

        display_care_section(
            "Soil Requirements",
            plant["soil"],
            "🪴"
        )

    with col2:
        display_care_section(
            "Temperature",
            plant["temperature"],
            "🌡️"
        )

        display_care_section(
            "Humidity",
            plant["humidity"],
            "💨"
        )

        display_care_section(
            "Fertilizer",
            plant["fertilizer"],
            "🌿"
        )

    st.divider()

    # ======================================================
    # MAINTENANCE
    # ======================================================

    st.subheader("Plant Maintenance")

    col1, col2 = st.columns(2)

    with col1:
        display_care_section(
            "Pruning",
            plant["pruning"],
            "✂️"
        )

    with col2:
        display_care_section(
            "Propagation",
            plant["propagation"],
            "🌱"
        )

    st.divider()

    # ======================================================
    # INDIAN SEASONAL CARE
    # ======================================================

    st.subheader("Seasonal Care Guide — India")

    seasons = {
        "☀️ Summer": plant["summer"],
        "🌧️ Monsoon": plant["monsoon"],
        "❄️ Winter": plant["winter"]
    }

    tabs = st.tabs(list(seasons.keys()))

    for tab, (season, advice) in zip(tabs, seasons.items()):
        with tab:
            st.markdown(f"### {season}")
            st.write(advice)

    st.divider()

    # ======================================================
    # COMMON PROBLEMS
    # ======================================================

    st.subheader("Common Problems to Watch For")

    st.warning(plant["problems"])

    st.caption(
        "These are potential problems associated with the "
        "plant, not a diagnosis of its current health."
    )

    st.divider()

    st.success(
        f"Care guide loaded for {selected_plant}."
    )

    st.caption(
        "BotaniQ Plant Care Intelligence | Phase 1"
    )


# ==========================================================
# STANDALONE EXECUTION
# ==========================================================

if __name__ == "__main__":
    st.set_page_config(
        page_title="BotaniQ - Plant Care",
        page_icon="🌿",
        layout="wide"
    )

    render_plant_care()
