PLANTS = [
    {
        "name": "Aloe Vera",
        "water": "Water every 2–3 weeks. Let the soil dry completely between watering.",
        "light": "Bright, indirect sunlight; a little gentle morning sun is fine.",
        "soil": "Well-draining cactus or succulent mix.",
        "tip": "Avoid leaving water in the centre of the plant or in its pot."
    },
    {
        "name": "Money Plant (Pothos)",
        "water": "Water when the top 2–3 cm of soil feels dry, usually every 1–2 weeks.",
        "light": "Bright, indirect light; it tolerates lower light.",
        "soil": "Loose, well-draining indoor potting mix.",
        "tip": "Trim long vines to encourage fuller growth."
    },
    {
        "name": "Snake Plant",
        "water": "Water every 2–4 weeks, less often in winter. Allow soil to dry fully.",
        "light": "Low to bright indirect light.",
        "soil": "Fast-draining succulent mix.",
        "tip": "Overwatering is the most common cause of problems."
    },
    {
        "name": "Peace Lily",
        "water": "Water when the top layer of soil starts to dry. Do not let it sit in water.",
        "light": "Medium to bright indirect light; avoid harsh direct sun.",
        "soil": "Moisture-retaining but well-draining potting mix.",
        "tip": "Drooping leaves can indicate thirst, but check the soil first."
    },
    {
        "name": "Tulsi (Holy Basil)",
        "water": "Water when the top 2 cm of soil is dry; frequency depends on heat and pot size.",
        "light": "At least 4–6 hours of sunlight, preferably morning sun.",
        "soil": "Fertile, well-draining soil.",
        "tip": "Pinch flower buds and tips to encourage leafy growth."
    },
    {
        "name": "Spider Plant",
        "water": "Water when the top 2–3 cm of soil is dry.",
        "light": "Bright, indirect light; avoid strong afternoon sun.",
        "soil": "Standard well-draining potting mix.",
        "tip": "Brown tips may be related to dry air, salts, or inconsistent watering."
    }
]

def diagnose_message(q):
    if "yellow" in q:
        return ("🍃 Yellow leaves can have several causes: overwatering, poor drainage, insufficient light, or natural ageing. "
                "Check the soil before watering again, ensure the pot drains, and inspect the underside of leaves. "
                "Tell me the plant name and whether the soil is wet or dry to narrow it down.")
    if "brown" in q or "tip" in q:
        return ("🍂 Brown leaf tips may be caused by irregular watering, low humidity, fertilizer/salt buildup, or direct sun. "
                "Trim only the dry portion with clean scissors and check the plant's light and watering routine.")
    if "wilt" in q or "droop" in q:
        return ("🌿 Wilting can come from either too little or too much water. Feel the soil: if it is dry, water thoroughly; "
                "if it is soggy, pause watering and check drainage and roots.")
    if "pest" in q or "bug" in q:
        return ("🐛 Inspect both sides of leaves and the stems. Isolate the affected plant, wipe visible pests away, "
                "and rinse leaves gently. Identify the pest before choosing a treatment; test any soap spray on a small area first.")
    if "spot" in q or "fungus" in q or "disease" in q:
        return ("🔎 Leaf spots can have fungal, bacterial, pest, or environmental causes. Avoid wetting foliage, improve airflow, "
                "remove badly affected leaves with clean tools, and avoid reusing contaminated soil.")
    return "Check soil moisture, drainage, light, and the underside of leaves. Tell me the plant name and symptoms for more specific guidance."

def get_plant_answer(message):
    q = message.lower().strip()

    if q in ["hi", "hello", "hey", "namaste"] or q.startswith(("hi ", "hello ", "hey ")):
        return "Hello! 🌱 I'm PlantCare, your plant-care helper. Ask me about watering, sunlight, soil, yellow leaves, pests, or a plant by name."

    if any(k in q for k in ["yellow", "yellowing", "brown", "wilting", "drooping", "spots", "pest", "bugs", "disease", "fungus"]):
        return diagnose_message(q)

    plant = next((p for p in PLANTS if p["name"].lower() in q), None)
    if plant:
        if any(k in q for k in ["water", "watering", "thirst"]):
            return f"💧 **{plant['name']}**: {plant['water']}"
        if any(k in q for k in ["sun", "light", "bright"]):
            return f"☀️ **{plant['name']}**: {plant['light']}"
        if any(k in q for k in ["soil", "pot", "repot"]):
            return f"🪴 **{plant['name']}**: {plant['soil']}"
        return (f"🌿 **{plant['name']} care guide**\n\n"
                f"💧 **Water:** {plant['water']}\n\n"
                f"☀️ **Light:** {plant['light']}\n\n"
                f"🪴 **Soil:** {plant['soil']}\n\n"
                f"✨ **Tip:** {plant['tip']}")

    if any(k in q for k in ["water", "watering"]):
        return "Most houseplants should be watered based on soil moisture, not a fixed calendar. Check the top 2–3 cm of soil first. What is your plant's name?"
    if any(k in q for k in ["sun", "light"]):
        return "Many indoor plants prefer bright, indirect light. Keep leaves away from harsh afternoon sun unless the plant is a sun-loving variety. Which plant do you have?"
    if any(k in q for k in ["fertilizer", "fertiliser", "manure", "compost"]):
        return "For many leafy houseplants, use a balanced liquid fertilizer at half strength during active growth, following its label. Avoid fertilizing a stressed or dormant plant."
    if any(k in q for k in ["soil", "repot", "pot"]):
        return "Choose a pot with drainage holes and a mix suited to your plant. Most indoor plants need an airy, well-draining potting mix."
    if any(k in q for k in ["plant", "care", "help"]):
        names = ", ".join(p["name"] for p in PLANTS)
        return f"I can help with watering, sunlight, soil, and common leaf problems. I have basic guides for: {names}. Ask a specific question."
    return "I'm a simple offline plant-care chatbot, so I use built-in plant-care information rather than an online AI service. Try asking: 'How often should I water Aloe Vera?' or 'Why are my plant leaves yellow?'"
