def estimate_workers(severity):

    if severity >= 85:
        return "4 Workers"

    elif severity >= 65:
        return "3 Workers"

    elif severity >= 40:
        return "2 Workers"

    else:
        return "1 Worker"


def estimate_time(severity):

    if severity >= 85:
        return "Within 24 Hours"

    elif severity >= 65:
        return "Within 72 Hours"

    elif severity >= 40:
        return "Within 1 Week"

    else:
        return "Routine Maintenance"


def generate_summary(
        infrastructure,
        hazard,
        count,
        area_percentage,
        confidence,
        severity,
        priority,
        repair_cost
):

    workers = estimate_workers(severity)
    repair_time = estimate_time(severity)

    summary = f"""
## 🤖 AI Inspection Summary

### 📍 Inspection Details

Infrastructure: {infrastructure}

Hazard Detected: {hazard}

---

### 📊 AI Findings

• Total Hazards Detected: {count}

• Largest Hazard Size: {area_percentage:.2f}% of image

• Detection Confidence: {confidence*100:.1f}%

• Severity Score: {severity}/100

• Priority Level: {priority}

---

### 💰 Resource Planning

• Predicted Repair Cost: ₹{repair_cost:,}

• Estimated Crew Required: {workers}

• Suggested Response Time: {repair_time}

---

### 🤖 AI Remarks

A total of {count} hazard(s) were identified during the inspection.
The largest detected defect occupies approximately
{area_percentage:.2f}% of the inspected image.

Based on the detected damage,
the overall infrastructure condition has been classified as
{priority} with a severity score of {severity}/100.

The estimated repair expenditure is ₹{repair_cost:,}.
Deploying {workers.lower()} is expected to complete
the repair within {repair_time.lower()}.

Early intervention is recommended to reduce accident risk,
prevent further infrastructure deterioration,
and minimise future maintenance costs.
"""

    return summary