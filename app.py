from pathlib import Path
import streamlit as st
import pandas as pd
from PIL import Image

from src.detector import run_detection
from src.severity import estimate_visual_priority
from src.database import initialize_database, add_inspection, get_inspections

st.set_page_config(page_title="CivicPulse", page_icon="🛣️", layout="wide")
initialize_database()

st.title("🛣️ CivicPulse")
st.caption("AI-powered road damage detection and urban infrastructure monitoring")

with st.sidebar:
    st.header("Project settings")
    model_path = st.text_input("Model weights path", "models/best.pt")
    confidence = st.slider("Detection confidence", 0.05, 0.95, 0.25, 0.05)
    st.info("If model weights are missing, the app runs in demo mode.")

tab_detect, tab_records, tab_about = st.tabs(
    ["Image inspection", "Inspection records", "About"]
)

with tab_detect:
    st.subheader("Upload a road image")
    uploaded = st.file_uploader(
        "Choose a JPG, JPEG or PNG image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded:
        image = Image.open(uploaded).convert("RGB")
        st.image(image, caption="Uploaded road image", use_container_width=True)

        if st.button("Analyse road image", type="primary"):
            with st.spinner("Checking image..."):
                annotated, detections, mode, message = run_detection(
                    image, model_path=model_path, confidence=confidence
                )

            if mode == "demo":
                st.warning(message)
                st.write(
                    "No AI prediction has been made. Add your trained model "
                    "weights to enable actual detection."
                )
            elif mode == "error":
                st.error(message)
            else:
                st.success(message)
                st.image(annotated, caption="Model output", use_container_width=True)

                if detections:
                    df = pd.DataFrame([
                        {
                            "Damage type": d["damage_type"],
                            "Confidence": round(d["confidence"], 3),
                            "Box width (px)": round(d["width"], 1),
                            "Box height (px)": round(d["height"], 1)
                        }
                        for d in detections
                    ])
                    st.dataframe(df, use_container_width=True)

                    priority = estimate_visual_priority(
                        detections, image.width, image.height
                    )
                    st.subheader("Preliminary visual priority")
                    st.write(priority["category"])
                    st.caption(priority["note"])

                    st.subheader("Save inspection record")
                    with st.form("inspection_form"):
                        location = st.text_input("Location / area (manual entry)")
                        lat_text = st.text_input("Latitude (optional)")
                        lon_text = st.text_input("Longitude (optional)")
                        notes = st.text_area("Inspection notes (optional)")
                        save = st.form_submit_button("Save records")

                    if save:
                        def parse_coordinate(value):
                            if not value.strip():
                                return None
                            return float(value)

                        try:
                            lat = parse_coordinate(lat_text)
                            lon = parse_coordinate(lon_text)
                            if lat is not None and not -90 <= lat <= 90:
                                raise ValueError("Latitude must be between -90 and 90.")
                            if lon is not None and not -180 <= lon <= 180:
                                raise ValueError("Longitude must be between -180 and 180.")

                            for d in detections:
                                add_inspection(
                                    damage_type=d["damage_type"],
                                    confidence=d["confidence"],
                                    visual_priority=priority["category"],
                                    location_text=location,
                                    latitude=lat,
                                    longitude=lon,
                                    notes=notes
                                )
                            st.success(f"Saved {len(detections)} inspection record(s).")
                        except ValueError as exc:
                            st.error(f"Please check the coordinates: {exc}")
                else:
                    st.info("The model returned no detections for this image.")

with tab_records:
    st.subheader("Saved inspection records")
    records = get_inspections()
    columns = [
        "ID", "Created (UTC)", "Damage type", "Confidence",
        "Visual priority", "Location", "Latitude", "Longitude", "Notes"
    ]
    if records:
        df = pd.DataFrame(records, columns=columns)
        st.metric("Saved detection records", len(df))
        st.dataframe(df, use_container_width=True)
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("Download records as CSV", csv, "civicpulse_records.csv", "text/csv")
    else:
        st.info("No inspection records saved yet.")

with tab_about:
    st.subheader("About this prototype")
    st.write(
        "CivicPulse is a student prototype for identifying visible road-surface "
        "damage from images and organising inspection records."
    )
    st.warning(
        "A photograph cannot establish pothole depth or structural safety. "
        "Visual priority is a basic heuristic, not an engineering assessment."
    )
    st.write("Current model status:", "Available" if Path(model_path).exists() else "Not configured (demo mode)")
