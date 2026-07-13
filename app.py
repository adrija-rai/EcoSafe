import streamlit as st
import os
from PIL import Image
import pandas as pd
import time

from detect import detect_potholes
from severity import analyze_hazard
import severity
print(severity.__file__)
from queue_manager import add_detection
from queue_manager import get_queue
from power_detection import detect_power_issue
from cost_predictor import predict_repair_cost
import queue_manager
print(queue_manager.__file__)
from summary_generator import generate_summary

# -------------------------------------------------
# Page Config
# -------------------------------------------------

st.set_page_config(
    page_title="EcoSafe",
    page_icon="🌍",
    layout="wide"
)

# -------------------------------------------------
# Sidebar
# -------------------------------------------------

st.sidebar.title("🌍 EcoSafe")

page = st.sidebar.radio(
    "Navigation",
    [
        "Detection",
        "Priority Queue",
        "Statistics",
        "About"
    ]
)

# =================================================
# DETECTION PAGE
# =================================================

if page == "Detection":

    st.title("🌍 EcoSafe")
    st.subheader("AI Infrastructure Inspection & Prioritization")

    st.divider()

    left, right = st.columns([1,1])

    # ---------------- Left Panel ----------------

    with left:

        infrastructure = st.selectbox(
            "Infrastructure Type",
            [
                "Road Infrastructure",
                "Power Infrastructure"
            ]
        )

        if infrastructure == "Power Infrastructure":

            power_hazard = st.selectbox(
                "Hazard Type",
                [
                    "Tree Near Power Line",
                    "Leaning Electric Pole",
                    "Damaged Transformer"
                ]
            )

        uploaded_file = st.file_uploader(
            "Upload Image",
            type=["jpg","jpeg","png"]
        )

        analyze = st.button(
            "🔍 Analyze",
            use_container_width=True
        )

    # ---------------- Right Panel ----------------
    with right:

        st.subheader("Uploaded Image")

        if uploaded_file is not None:

            image = Image.open(uploaded_file)

            st.image(
                image,
                use_container_width=True
            )

            os.makedirs("temp", exist_ok=True)

            image_path = os.path.join("temp", uploaded_file.name)

            image.save(image_path)

        else:

            st.info("No image uploaded.")

        st.divider()

    # -------------------------------------------------
    # AI Result
    # -------------------------------------------------

    st.subheader("AI Detection Result")
    if analyze and uploaded_file:

        with st.spinner("Analyzing Image..."):

            # =================================================
            # ROAD INFRASTRUCTURE
            # =================================================

            if infrastructure == "Road Infrastructure":

                result = detect_potholes(image_path)

                detections = result["detections"]
                annotated_image = result["annotated_image"]
                count = result["count"]

                if count == 0:

                    st.warning("No potholes detected.")
                    st.stop()

                largest = max(
                    detections,
                    key=lambda x: x["area_percentage"]
                )

                analysis = analyze_hazard(
                    infrastructure,
                    largest["area_percentage"],
                    largest["confidence"],
                    count
                )

                detection = largest["hazard"]

                severity = analysis["severity"]
                priority = analysis["priority"]
                recommendation = analysis["recommendation"]
                repair_cost = predict_repair_cost(
                severity,
                largest["area_percentage"],
                count
                )
                summary = generate_summary(
                    infrastructure,
                    detection,
                    count,
                    largest["area_percentage"],
                    largest["confidence"],
                    severity,
                    priority,
                    repair_cost
                )

            # =================================================
            # POWER INFRASTRUCTURE
            # =================================================

            else:

                power = detect_power_issue(power_hazard)

                detection = power["hazard"]
                severity = power["severity"]

                analysis = analyze_hazard(
                    infrastructure,
                    8,
                    power["confidence"],
                    1
                )

                priority = analysis["priority"]
                recommendation = analysis["recommendation"]

                annotated_image = image_path
                count = 1

                repair_cost = predict_repair_cost(
                    severity,
                    8,
                    1
                )

                summary = generate_summary(
                    infrastructure,
                    detection,
                    1,
                    8,
                    power["confidence"],
                    severity,
                    priority,
                    repair_cost
                )

        # =================================================
        # Save to Queue
        # =================================================

        
        #repair_cost = 95000

        add_detection(
            infrastructure,
            detection,
            severity,
            priority,
            repair_cost,
            summary
        )

        # =================================================
        # Display Results
        # =================================================

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric(
                "Detected Hazard",
                detection
            )

        with c2:
            st.metric(
                "Severity Score",
                f"{severity}/100"
            )

        with c3:
            st.metric(
                "Priority",
                priority
            )

        st.subheader("Detected Image")

        st.image(
            annotated_image,
            use_container_width=True
        )

        st.progress(severity / 100)

        st.metric(
            "Estimated Repair Cost",
            f"₹{repair_cost:,}"
        )


        st.subheader("Recommended Actions")

        for item in recommendation:
            st.success(item)

        if infrastructure == "Road Infrastructure":
            st.metric(
                "Total Potholes Detected",
                count
            )

    else:

        st.info("Upload an image and click Analyze.")

# =================================================
# PRIORITY PAGE
# =================================================

elif page == "Priority Queue":

    st.title("Repair Priority Queue")

    df = get_queue()

    table = df.drop(columns=["Summary"])

    st.dataframe(
    df,
    hide_index=True,
    use_container_width=True
    )

    st.divider()

    st.subheader("🤖 AI Inspection Summaries")

    for i, row in df.iterrows():

        with st.expander(
            f"Inspection #{row['ID']} | {row['Hazard']} | {row['Priority']}"
        ):

            st.markdown(row["Summary"])
# =================================================
# STATISTICS
# =================================================

elif page == "Statistics":

    st.title("Infrastructure Statistics")

    a,b,c,d = st.columns(4)

    a.metric("Images Processed","138")
    b.metric("Road Hazards","56")
    c.metric("Power Hazards","23")
    d.metric("Critical Cases","18")

    st.divider()

    st.subheader("Project Impact")

    st.write("Estimated Repair Requests Generated : 79")

    st.write("Estimated Citizens Benefited : 3,200+")

    st.write("Average Detection Confidence : 94%")

# =================================================
# ABOUT
# =================================================

else:

    st.title("About EcoSafe")

    st.markdown("""

### 🌍 EcoSafe

EcoSafe is an AI-powered infrastructure monitoring platform.

### Current Prototype

✅ Pothole Detection

🚧 Priority Scoring

📊 Government Repair Queue

### Future Modules

⚡ Power Infrastructure

💧 Water Infrastructure

🚦 Traffic Infrastructure

### Vision

Enable municipalities to detect infrastructure defects early,
prioritize repairs using AI, and improve public safety.

""")