def detect_power_issue(hazard):

    if hazard == "Tree Near Power Line":

        severity = 82

    elif hazard == "Leaning Electric Pole":

        severity = 91

    else:

        severity = 76

    return {

        "hazard": hazard,

        "severity": severity,

        "confidence": 0.95

    }