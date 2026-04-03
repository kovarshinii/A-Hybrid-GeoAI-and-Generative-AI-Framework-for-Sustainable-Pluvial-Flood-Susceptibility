# CELL 1: Decision generator

def generate_decision(profile, df):

    actions = []

    if profile["Risk_Level"] == "Very_High":
        actions.append("🚨 Immediate evacuation and emergency response")

    if profile["Rainfall"] > df["Rainfall"].mean():
        actions.append("🌧️ Activate rainfall monitoring system")

    if profile["Drainage"] < df["Drainage"].mean():
        actions.append("🛠️ Improve drainage infrastructure")

    if profile["Slope"] > df["Slope"].mean():
        actions.append("⛰️ Apply slope stabilization techniques")

    actions.append("🌱 Promote sustainable land management")

    return actions

# CELL 2: Sustainability score

def sustainability_score(profile, df):

    score = 0

    if profile["Risk_Level"] == "Very_High":
        score += 3
    elif profile["Risk_Level"] == "High":
        score += 2
    elif profile["Risk_Level"] == "Moderate":
        score += 1

    if profile["Drainage"] < df["Drainage"].mean():
        score += 2

    if profile["Rainfall"] > df["Rainfall"].mean():
        score += 1

    return score