"""BotaniQ treatment recommendations linked to disease_knowledge.py."""
from __future__ import annotations
from typing import Any
from disease_knowledge import get_diseases_for_plant

ALIASES = {
    "brown spots": "brown_spots", "brown spot": "brown_spots",
    "black spots": "black_spots", "black spot": "black_spots",
    "yellow leaves": "yellow_leaves", "yellowing": "yellow_leaves",
    "brown edges": "brown_edges", "water soaked spots": "water_soaked_spots",
    "water-soaked spots": "water_soaked_spots", "white powder": "white_powder",
    "leaf curl": "leaf_curl", "curled leaves": "leaf_curl",
    "deformed leaves": "deformed_leaves", "slow growth": "slow_growth",
    "leaf fall": "leaf_fall", "black leaves": "black_leaves",
    "brown leaves": "brown_leaves", "wet soil": "wet_soil",
    "root rot": "root_rot", "stem rot": "stem_rot", "leaf burn": "leaf_burn",
    "yellow spots": "yellow_spots", "mottled leaves": "mottled_leaves",
    "flower drop": "flower_drop", "fruit drop": "fruit_drop",
    "poor fruiting": "poor_fruiting", "no flowering": "no_flowering",
    "root damage": "root_damage", "stem weakness": "stem_weakness",
    "leaf wilting": "leaf_wilting", "wilting": "wilting",
}
GENERAL_STEPS = [
    "Check soil moisture below the surface and confirm that excess water can drain freely.",
    "Inspect both sides of leaves, stems and (where practical) roots for pests, lesions or decay.",
    "Remove only clearly dead or severely affected material with clean tools; dispose of diseased debris appropriately.",
    "Keep light, airflow and spacing appropriate for the selected plant; avoid sudden environmental changes.",
    "Photograph the affected area and monitor new growth over the next 5–7 days.",
]
SAFETY = [
    "Do not mix pesticides, fungicides, oils or household chemicals.",
    "Do not apply a chemical treatment solely from a symptom match. Confirm the cause and follow a locally registered product label and qualified agricultural advice.",
    "Keep children and pets away from treated areas for the period specified on the product label.",
    "Avoid spraying during strong sun, high heat or windy conditions unless the label specifically permits it.",
]
def _token(value: Any) -> str:
    raw = " ".join(str(value).strip().casefold().replace("-", " ").split())
    return ALIASES.get(raw, raw.replace(" ", "_"))
def _symptom_set(symptoms: Any) -> set[str]:
    if symptoms is None: return set()
    if isinstance(symptoms, str): items = [x.strip() for x in symptoms.replace(";", ",").split(",")]
    elif isinstance(symptoms, dict): items = [k for k,v in symptoms.items() if v]
    else:
        try: items = list(symptoms)
        except TypeError: items = [symptoms]
    return {_token(x) for x in items if str(x).strip()}
def _diagnosis_label(diagnosis: Any) -> str | None:
    if diagnosis is None: return None
    if isinstance(diagnosis, str): return diagnosis.strip() or None
    if isinstance(diagnosis, dict):
        for key in ("name", "disease", "diagnosis", "condition", "predicted_disease"):
            if diagnosis.get(key): return str(diagnosis[key]).strip()
    if isinstance(diagnosis, (list, tuple)) and diagnosis: return _diagnosis_label(diagnosis[0])
    for key in ("name", "disease", "diagnosis", "condition"):
        value = getattr(diagnosis, key, None)
        if value: return str(value).strip()
    return None
def get_treatment_recommendations(plant_name: str, symptoms: Any=None, diagnosis: Any=None, max_results: int=3) -> dict:
    plant = str(plant_name or "").strip(); observed = _symptom_set(symptoms); label = _diagnosis_label(diagnosis)
    if not plant:
        return {"status":"needs_plant", "plant":None, "message":"Select a plant to see relevant care guidance.", "matches":[], "general_steps":GENERAL_STEPS[:], "safety":SAFETY[:]}
    patterns = get_diseases_for_plant(plant); matches=[]
    for item in patterns:
        required={_token(x) for x in item.get("required_any", [])}; supporting={_token(x) for x in item.get("supporting", [])}
        req_hits=sorted(required & observed); support_hits=sorted(supporting & observed)
        exact=bool(label and label.casefold()==str(item.get("name","")).casefold())
        if not req_hits and not exact: continue
        score=2*len(req_hits)+len(support_hits)+(3 if exact else 0)
        matches.append({"name":item.get("name","Possible condition"),"score":score,"required_matches":req_hits,"supporting_matches":support_hits,"explanation":item.get("explanation",""),"care_steps":list(item.get("care",[])),"basis":"provided diagnosis" if exact else "symptom pattern"})
    matches.sort(key=lambda x:(x["score"],len(x["required_matches"]),len(x["supporting_matches"])),reverse=True)
    matches=matches[:max(1,int(max_results))]
    if not observed and not label: status,message="needs_symptoms","Select visible symptoms to find relevant care guidance."
    elif matches: status,message="matches_found","These care plans match some selected evidence. They are possibilities, not a confirmed diagnosis."
    else: status,message="no_pattern_match","No disease pattern in the current knowledge base matches this combination. Use the general checks below; this does not mean the plant is disease-free."
    return {"status":status,"plant":plant,"message":message,"observed_symptoms":sorted(observed),"matches":matches,"database_patterns_checked":len(patterns),"general_steps":GENERAL_STEPS[:],"safety":SAFETY[:],"chemical_treatment_note":"No pesticide or fungicide is prescribed automatically. Confirm the cause and use only locally registered products according to their label and qualified local advice."}
def render_treatment_recommendations(plant_name: str, symptoms: Any=None, diagnosis: Any=None, st: Any=None) -> dict:
    if st is None: import streamlit as st
    result=get_treatment_recommendations(plant_name,symptoms,diagnosis)
    st.subheader("🌿 Treatment & Recovery Plan"); st.info(result["message"])
    for i,match in enumerate(result["matches"],1):
        with st.expander(f"{i}. {match['name']}",expanded=(i==1)):
            if match["explanation"]: st.write(match["explanation"])
            if match["required_matches"]: st.caption("Key symptoms matched: "+", ".join(match["required_matches"]))
            if match["supporting_matches"]: st.caption("Supporting symptoms: "+", ".join(match["supporting_matches"]))
            st.markdown("**Care steps from the BotaniQ knowledge base**")
            for step in match["care_steps"]: st.markdown(f"- {step}")
    st.markdown("**General checks and recovery monitoring**")
    for step in result["general_steps"]: st.markdown(f"- {step}")
    with st.expander("Treatment safety"):
        for note in result["safety"]: st.markdown(f"- {note}")
        st.warning(result["chemical_treatment_note"])
    st.caption("BotaniQ provides decision support, not laboratory confirmation. Seek local agricultural or horticultural advice for severe or fast-spreading problems.")
    return result
