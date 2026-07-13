"""
EcoSafe - Severity Assessment Engine
------------------------------------
Calculates:
1. Severity Score (0-100)
2. Priority Level
3. Recommended Action
"""

# ---------------------------------------------
# Priority Calculation
# ---------------------------------------------

def get_priority(score):

    if score >= 85:
        return "🔴 CRITICAL"

    elif score >= 65:
        return "🟠 HIGH"

    elif score >= 40:
        return "🟡 MEDIUM"

    else:
        return "🟢 LOW"


# ---------------------------------------------
# Recommendation Engine
# ---------------------------------------------

def get_recommendation(infrastructure, score):

    if infrastructure == "Road Infrastructure":

        if score >= 85:
            return [
                "Dispatch Road Repair Team",
                "Install Warning Barricades",
                "Repair within 24 Hours"
            ]

        elif score >= 65:
            return [
                "Schedule Repair within 72 Hours",
                "Monitor Traffic"
            ]

        elif score >= 40:
            return [
                "Add to Maintenance Schedule"
            ]

        else:
            return [
                "No Immediate Action Required"
            ]

    # ---------------- POWER ----------------

    else:

        if score >= 85:
            return [
                "Emergency Inspection",
                "Notify Electricity Department",
                "Restrict Public Access"
            ]

        elif score >= 65:
            return [
                "Inspect within 24 Hours",
                "Monitor Hazard"
            ]

        elif score >= 40:
            return [
                "Routine Inspection"
            ]

        else:
            return [
                "No Immediate Action Required"
            ]


# ---------------------------------------------
# Severity Calculation
# ---------------------------------------------

def calculate_severity(area_percentage, confidence, pothole_count):

    # Largest pothole contributes up to 50 points
    area_score = min(area_percentage * 10, 50)

    # Number of potholes contributes up to 30 points
    count_score = min(pothole_count * 6, 30)

    # Confidence contributes up to 20 points
    confidence_score = confidence * 20

    score = int(area_score + count_score + confidence_score)

    return min(score, 100)

# ---------------------------------------------
# Complete Analysis
# ---------------------------------------------

def analyze_hazard(
    infrastructure,
    area_percentage,
    confidence,
    pothole_count
):
    severity = calculate_severity(
    area_percentage,
    confidence,
    pothole_count
    )   

    priority = get_priority(severity)

    recommendation = get_recommendation(
        infrastructure,
        severity
    )

    return {

        "severity": severity,

        "priority": priority,

        "recommendation": recommendation

    }


# ---------------------------------------------
# Test Program
# ---------------------------------------------

if __name__ == "__main__":

    result = analyze_hazard(

        infrastructure="Road Infrastructure",

        area_percentage=82,

        confidence=0.91,

        pothole_count=5

    )

    print(result)