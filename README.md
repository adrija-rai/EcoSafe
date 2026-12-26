# EcoSafe
### AI Infrastructure Inspection & Prioritization

EcoSafe is an AI-powered infrastructure inspection and prioritization system designed to identify potential infrastructure hazards and assist in maintenance planning. The project aims to improve public safety and support more efficient infrastructure management through computer vision and intelligent analysis.

## Overview

EcoSafe focuses on detecting infrastructure-related issues and prioritizing them based on their severity.

The current prototype focuses on:
- **Road Infrastructure:** AI-based pothole detection and severity prioritization.
- **Power Infrastructure:** Development of a powerline inspection module.
- **PowerHeal Grid:** A self-healing electrical distribution network module under development.

## Features

- Pothole detection using YOLOv11.
- Image-based infrastructure inspection.
- Severity assessment using detection parameters.
- Prioritization of detected issues.
- Interactive interface built using Streamlit.
- Modular design for future infrastructure integrations.

## Tech Stack

- **Python**
- **YOLOv11**
- **Streamlit**
- **OpenCV**
- **Pandas**
- **Machine Learning**

## Project Structure

## Getting Started

### 1. Clone the Repository

```bash
git clone <repository-url>
cd EcoSafe
```

### 2. Create a Virtual Environment

```bash
python -m venv ecosafe_env
```

Activate it:

**Linux / Xubuntu**
```bash
source ecosafe_env/bin/activate
```

**Windows**
```bash
ecosafe_env\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Social Impact

EcoSafe aims to contribute to safer and more sustainable communities by:
- Supporting early identification of infrastructure hazards.
- Assisting maintenance teams in prioritizing critical issues.
- Reducing the risk associated with damaged infrastructure.
- Promoting efficient and data-driven infrastructure management.

## Sustainable Development Goals

- **SDG 9 – Industry, Innovation and Infrastructure**
- **SDG 11 – Sustainable Cities and Communities**
- **SDG 12 – Responsible Consumption and Production**

## Future Scope

- Integration of real-time infrastructure monitoring.
- Expansion of AI-based powerline inspection.
- Integration of the PowerHeal self-healing grid module.
- Improved severity assessment and prioritization.
- Deployment using real-world infrastructure data.

## Project Status

EcoSafe is currently under development. The road infrastructure inspection module is implemented as a prototype, while additional modules are being developed.

---

*EcoSafe — Towards safer, smarter, and more sustainable infrastructure.*
