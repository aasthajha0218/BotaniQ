
# ==========================================
# BOTANIQ - ENVIRONMENTAL INTELLIGENCE
# ==========================================

def analyze_environment(
    plant_name,
    sunlight,
    watering,
    soil_moisture,
    temperature
):
    """
    Analyse environmental conditions and identify
    possible plant-care problems.
    """

    findings = []
    recommendations = []

    # --------------------------------------
    # RULE 1: WATERING ANALYSIS
    # --------------------------------------

    if soil_moisture == "Wet" and watering == "Daily":

        findings.append(
            "Possible overwatering due to frequent watering "
            "and persistently wet soil."
        )

        recommendations.append(
            "Allow the soil to dry appropriately before watering again."
        )

        recommendations.append(
            "Check whether the pot has proper drainage."
        )

    elif soil_moisture == "Dry":

        findings.append(
            "The soil is dry, which may indicate insufficient watering."
        )

        recommendations.append(
            "Check the plant's watering requirements and water when needed."
        )

    # --------------------------------------
    # RULE 2: SUNLIGHT ANALYSIS
    # --------------------------------------

    if plant_name == "Money Plant" and sunlight == "Direct":

        findings.append(
            "Excessive direct sunlight may cause leaf scorching."
        )

        recommendations.append(
            "Move the plant to a location with bright indirect light."
        )

    elif plant_name in ["Tomato", "Rose", "Hibiscus"] and sunlight == "Low":

        findings.append(
            "Insufficient sunlight may affect plant growth."
        )

        recommendations.append(
            "Check the plant's light requirements and provide "
            "a suitable brighter location."
        )

    # --------------------------------------
    # RULE 3: TEMPERATURE ANALYSIS
    # --------------------------------------

    if temperature < 10:

        findings.append(
            "Low temperature may cause stress to the plant."
        )

        recommendations.append(
            "Protect the plant from cold conditions."
        )

    elif temperature > 35:

        findings.append(
            "High temperature may cause heat stress."
        )

        recommendations.append(
            "Protect the plant from excessive heat and monitor soil moisture."
        )

    # --------------------------------------
    # RULE 4: GENERAL OBSERVATIONS
    # --------------------------------------

    if not findings:

        findings.append(
            "No major environmental concern was identified "
            "by the current rules."
        )

        recommendations.append(
            "Continue monitoring the plant's growing conditions."
        )

    # --------------------------------------
    # RETURN RESULTS
    # --------------------------------------

    return {
        "plant": plant_name,
        "findings": findings,
        "recommendations": recommendations
    }
