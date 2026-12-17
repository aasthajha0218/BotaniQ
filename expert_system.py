"""BotaniQ diagnostic engine v5: pest-first, evidence-ranked fallback assessment."""
from knowledge_base import DISEASE_RULES, PLANTS
from disease_knowledge import PLANT_DISEASES, get_diseases_for_plant

PEST_RULES = {
    "Possible mealybug infestation": {"keys": {"mealybugs"}, "support": {"sticky_leaves", "ants", "leaf_curl"}, "care": ["Isolate the affected plant where practical.", "Inspect leaf joints and leaf undersides for cottony clusters.", "Remove small visible colonies with a damp cotton swab; avoid damaging the plant.", "Recheck every few days and seek locally approved control advice if the infestation persists."]},
    "Possible aphid infestation": {"keys": {"aphids"}, "support": {"sticky_leaves", "ants", "leaf_curl", "deformed_leaves"}, "care": ["Inspect tender shoots and leaf undersides for clustered insects.", "For a small infestation, dislodge insects with a gentle stream of water.", "Remove badly infested shoot tips only if this will not harm the plant.", "Monitor new growth for reinfestation."]},
    "Possible whitefly infestation": {"keys": {"whiteflies"}, "support": {"sticky_leaves", "yellow_leaves", "mottled_leaves"}, "care": ["Gently disturb the plant and inspect for tiny white insects taking flight.", "Check leaf undersides for immature whitefly stages.", "Remove heavily infested leaves only when appropriate.", "Use monitoring traps and locally approved controls if needed."]},
    "Possible spider mite infestation": {"keys": {"spider_mites", "webbing"}, "support": {"bronze_leaves", "yellow_leaves", "silver_streaks"}, "care": ["Inspect leaf undersides with a magnifier for moving mites and fine webbing.", "Rinse foliage gently where the plant tolerates it.", "Reduce dust and avoid water stress.", "Recheck regularly; confirm mites before choosing a miticide."]},
    "Possible thrips infestation": {"keys": {"thrips"}, "support": {"silver_streaks", "deformed_leaves", "flower_drop", "black_spots"}, "care": ["Inspect flowers and young leaves for slender insects and feeding scars.", "Remove badly damaged flowers or leaves if appropriate.", "Monitor with suitable sticky traps.", "Confirm thrips before using any locally registered control product."]},
    "Possible scale insect infestation": {"keys": {"scale_insects"}, "support": {"sticky_leaves", "ants", "yellow_leaves"}, "care": ["Check stems and leaf veins for fixed shell-like bumps.", "Test a bump gently to see whether it is an insect rather than plant tissue.", "Remove small colonies carefully where possible.", "Monitor nearby plants for spread."]},
    "Possible caterpillar or leaf-chewing pest": {"keys": {"caterpillars", "chewed_leaves", "holes_in_leaves"}, "support": {"insect_eggs", "stem_boring"}, "care": ["Inspect leaves, stems and undersides for larvae, eggs and fresh droppings.", "Hand-pick visible caterpillars where safe and practical.", "Remove egg masses and badly damaged debris.", "Identify the pest before selecting a targeted control."]},
    "Possible stem-boring pest": {"keys": {"stem_boring"}, "support": {"wilting", "stem_weakness", "holes_in_leaves"}, "care": ["Inspect holes for fresh frass or tunnelling.", "Prune and dispose of severely damaged stems only when appropriate.", "Avoid inserting chemicals or household substances into stems.", "Seek local horticultural advice for valuable or woody plants."]},
}

GENERAL_PROFILES = {
    "Possible overwatering or poor drainage": ({"wet_soil", "waterlogging", "poor_drainage"}, {"yellow_leaves", "wilting", "root_rot", "slow_growth"}, ["Allow the growing medium to drain; empty standing water from trays.", "Check moisture below the surface before watering again.", "Inspect roots if the plant continues to decline."]),
    "Possible underwatering": ({"dry_soil"}, {"wilting", "drooping_leaves", "brown_edges", "leaf_fall"}, ["Water thoroughly according to the plant's needs, allowing excess water to drain.", "Check soil moisture below the surface before the next watering.", "Avoid alternating severe drying and waterlogging."]),
    "Possible fungal leaf disease": ({"white_powder", "orange_pustules", "brown_spots", "black_spots"}, {"yellow_spots", "leaf_fall", "water_soaked_spots"}, ["Keep foliage as dry as practical and improve airflow.", "Avoid overhead watering late in the day.", "Remove badly affected fallen debris with clean tools.", "Confirm the disease before applying a fungicide."]),
    "Possible nutrient or root-zone stress": ({"yellow_veins", "pale_leaves", "purple_leaves", "slow_growth"}, {"small_leaves", "yellow_leaves", "brown_edges"}, ["Check drainage and root health before adding fertiliser.", "Review recent feeding and soil conditions.", "Use a balanced fertiliser only at the label rate and during active growth."]),
    "Possible viral or other systemic symptom pattern": ({"mottled_leaves", "deformed_leaves"}, {"yellow_leaves", "small_leaves", "slow_growth"}, ["Isolate the plant if a contagious disease is suspected.", "Inspect for sap-feeding insects that can spread plant viruses.", "Do not propagate symptomatic material; seek local expert confirmation."]),
}

def normalize(value):
    return str(value or "").strip().casefold().replace("-", "_").replace(" ", "_")

def resolve_plant_name(plant_name):
    requested = normalize(plant_name)
    for name, details in PLANTS.items():
        if normalize(name) == requested or normalize(details.get("botanical_name", "")) == requested:
            return name
        if any(normalize(a) == requested for a in details.get("aliases", [])):
            return name
    return str(plant_name or "").strip()

def _result(name, score, matched, explanation, care, category, strength):
    return {"name": name, "score": int(score), "matched_symptoms": list(matched), "explanation": explanation, "care": list(care), "category": category, "confidence": strength}

def evaluate_general_rules(plant, symptoms):
    out=[]
    # Keep existing knowledge-base rules where they match, but do not require them for pest assessment.
    for rule in DISEASE_RULES:
        name=rule.get("name", "Possible plant health issue")
        supported={normalize(x) for x in rule.get("plants", [])}
        if supported and normalize(plant) not in supported: continue
        rule_symptoms={normalize(x) for x in rule.get("symptoms", rule.get("required_any", []))}
        hits=rule_symptoms & symptoms
        if hits:
            out.append(_result(name, 5+2*len(hits), hits, rule.get("explanation", "Some selected observations match this general rule."), rule.get("care", []), "General plant health", "Preliminary evidence match"))
    return out

def evaluate_plant_diseases(plant, symptoms):
    out=[]
    for disease in get_diseases_for_plant(plant):
        required={normalize(x) for x in disease.get("required_any", [])}; supporting={normalize(x) for x in disease.get("supporting", [])}
        req=required & symptoms; sup=supporting & symptoms
        if req:
            out.append(_result(disease.get("name", "Possible plant disease"), 6+3*len(req)+2*len(sup), req|sup, disease.get("explanation", "Selected symptoms overlap with this plant-specific pattern."), disease.get("care", []), "Plant-specific disease", "Stronger evidence match" if sup else "Preliminary evidence match"))
    return out

def diagnose_plant(plant_name, selected_symptoms, soil_moisture=None, watering=None, sunlight=None, temperature=None):
    plant=resolve_plant_name(plant_name)
    symptoms={normalize(x) for x in (selected_symptoms or [])}
    moisture=normalize(soil_moisture)
    if moisture == "wet": symptoms.add("wet_soil")
    elif moisture == "dry": symptoms.add("dry_soil")
    if not plant or not symptoms: return []
    candidates=[]
    # Pests are evaluated independently of plant-specific disease coverage.
    for name, profile in PEST_RULES.items():
        hits=profile["keys"] & symptoms
        if hits:
            support=profile["support"] & symptoms
            candidates.append(_result(name, 9+4*len(hits)+2*len(support), hits|support, "Observed pest signs match this pest group. Confirm visually before treatment; some signs overlap between pests.", profile["care"], "Pest assessment", "Strong visual clue" if len(hits)>1 or support else "Preliminary pest clue"))
    for name,(defining,supporting,care) in GENERAL_PROFILES.items():
        hits=defining & symptoms
        if hits:
            extra=supporting & symptoms
            # Specific pest observations should rank ahead of generic leaf damage.
            score=6+3*len(hits)+len(extra)
            if name == "Possible overwatering or poor drainage" and "dry_soil" in symptoms: score-=8
            if name == "Possible underwatering" and ("wet_soil" in symptoms or "waterlogging" in symptoms): score-=8
            candidates.append(_result(name, score, hits|extra, "The selected observations support this broad cause, but additional checks may be needed to distinguish alternatives.", care, "General plant health", "Stronger evidence match" if extra else "Preliminary evidence match"))
    candidates.extend(evaluate_general_rules(plant, symptoms))
    candidates.extend(evaluate_plant_diseases(plant, symptoms))
    # Merge duplicate names, keep best score; no arbitrary top-two gap rejection.
    unique={}
    for c in candidates:
        key=normalize(c["name"])
        if key not in unique or c["score"]>unique[key]["score"]: unique[key]=c
    ranked=sorted(unique.values(), key=lambda x:x["score"], reverse=True)
    if not ranked:
        # Useful fallback assessment: never invent a named disease, but return an assessment for supplied evidence.
        return [_result("Unclassified plant stress — further checks needed", 1, symptoms, "The selected symptoms are recorded, but the current knowledge base does not support naming a specific pest or disease. Check the plant carefully and add more observations.", ["Inspect both sides of leaves and young shoots for insects, eggs, webbing or residue.", "Check soil moisture below the surface and verify drainage.", "Photograph affected areas and monitor whether symptoms spread.", "Avoid pesticide or fungicide use until the cause is better identified."], "General assessment", "Insufficient evidence for a specific cause")]
    for c in ranked:
        c["confidence"] = c["confidence"] + " — not a calibrated probability"
    return ranked[:3]

def get_diagnostic_statistics():
    return {"general_diagnostic_patterns": len(GENERAL_PROFILES)+len(PEST_RULES), "plant_specific_disease_patterns": len(PLANT_DISEASES), "plants_in_catalogue": len(PLANTS)}
