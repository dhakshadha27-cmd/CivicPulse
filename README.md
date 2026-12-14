# CivicPulse
## AI-Powered Road Damage Detection and Urban Infrastructure Monitoring System

CivicPulse is a student project prototype for detecting visible road-surface damage from images and maintaining inspection records.

> **Development status:** Starter scaffold. The application can run in demo mode before a trained model is available. Real AI predictions require training or supplying compatible model weights.

## Planned capabilities
- Upload a road image.
- Detect visible road-damage categories using an object-detection model.
- Display annotated predictions and confidence scores.
- Estimate a preliminary visual priority category (not an engineering safety assessment).
- Save inspection records with manually supplied location details.
- Review records and simple analytics in a Streamlit dashboard.

## Technology
Python, Ultralytics YOLO, OpenCV, Streamlit, Pandas, SQLite.

## Project structure
```text
CivicPulse_Starter/
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
├── config/
│   └── classes.yaml
├── data/
│   └── README.md
├── models/
│   └── README.md
├── notebooks/
│   └── 01_dataset_exploration.py
├── src/
│   ├── __init__.py
│   ├── detector.py
│   ├── severity.py
│   └── database.py
└── docs/
    └── DEVELOPMENT_PLAN.md
```

## Setup
Python 3.10 or 3.11 is recommended.

```bash
python -m venv .venv
```

Activate the environment:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Run the dashboard:
```bash
streamlit run app.py
```

The app starts in **demo mode** if no trained model is configured. Demo mode is for testing the interface only; it does not make real AI predictions.

## Add a trained model
1. Prepare a road-damage dataset with image bounding-box annotations.
2. Convert annotations to the YOLO detection format.
3. Train and evaluate a YOLO model.
4. Save the best weights as `models/best.pt`.
5. In the dashboard sidebar, select **Use trained model**.

The model class names should correspond to the categories in `config/classes.yaml`. Confirm the class order in your dataset YAML and model before evaluating predictions.

## Dataset notes
RDD2022 is one possible starting dataset. Review its original repository, terms, and citation requirements before downloading or redistributing any data. Do not commit the full dataset to GitHub. See `data/README.md`.

## Important limitations
- A single photograph cannot reliably measure pothole depth, structural integrity, or actual road safety.
- The severity label in this starter app is a simple visual-priority heuristic, not a validated civil-engineering rating.
- Location is manually entered. GPS capture and map integration are future extensions.
- The app is a prototype and does not automatically send complaints to a municipal authority.

## Before submission
- Train and evaluate your own model.
- Test on images not used for training.
- Replace demo content with measured results.
- Add screenshots, dataset attribution, model details, and limitations.
- Check all package versions and institutional project requirements.
