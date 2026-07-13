import pandas as pd
import os

QUEUE_FILE = "repair_queue.csv"


# ---------------------------------------------
# Create Queue File
# ---------------------------------------------

def initialize_queue():

    if not os.path.exists(QUEUE_FILE):

        df = pd.DataFrame(columns=[
            "ID",
            "Infrastructure",
            "Hazard",
            "Severity",
            "Priority",
            "Estimated Budget",
            "Summary"
        ])

        df.to_csv(QUEUE_FILE, index=False)


# ---------------------------------------------
# Budget Estimation
# ---------------------------------------------




# ---------------------------------------------
# Add Detection
# ---------------------------------------------

def add_detection(
        infrastructure,
        hazard,
        severity,
        priority,
        repair_cost,
        summary
):

    initialize_queue()

    df = pd.read_csv(QUEUE_FILE)

    if len(df) == 0:
        next_id = 1001
    else:
        next_id = int(df["ID"].max()) + 1



    new_row = pd.DataFrame([{

        "ID": next_id,

        "Infrastructure": infrastructure,

        "Hazard": hazard,

        "Severity": severity,

        "Priority": priority,

        "Estimated Budget": f"₹{repair_cost:,}",

        "Summary": summary
    }])

    df = pd.concat([df, new_row], ignore_index=True)

    df = df.sort_values(
        by="Severity",
        ascending=False
    )

    df.to_csv(
        QUEUE_FILE,
        index=False
    )


# ---------------------------------------------
# Read Queue
# ---------------------------------------------

def get_queue():

    initialize_queue()

    return pd.read_csv(QUEUE_FILE)