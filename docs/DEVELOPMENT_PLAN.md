# CivicPulse development plan

## Milestone 1 — Dataset understanding
- Obtain a permitted road-damage dataset.
- Read its licence and citation instructions.
- Inspect images and annotation files.
- Record class names, counts, and image dimensions.

## Milestone 2 — Dataset preparation
- Convert bounding boxes into YOLO normalized format.
- Verify class IDs and boxes visually.
- Create train, validation, and test splits.
- Keep related or near-duplicate images from leaking across splits where possible.

## Milestone 3 — Model training
- Start from a suitable pretrained object detector.
- Train using training data and validate during development.
- Save training configuration, model version, and random seed.
- Do not use the test set to tune the model.

## Milestone 4 — Evaluation
- Evaluate on held-out test images.
- Report precision, recall, mAP50, and mAP50-95 where available.
- Include examples of false positives and missed detections.
- Describe dataset and real-world limitations.

## Milestone 5 — Application integration
- Place compatible weights at `models/best.pt`.
- Test inference through `src/detector.py`.
- Check the app with clear, blurry, dark, and undamaged road images.
- Save inspection records with manually entered location data.

## Milestone 6 — Future improvements
- GPS metadata extraction with user consent.
- Interactive map of saved records.
- Duplicate report detection.
- User authentication and role-based access.
- Field validation with locally collected images.
- Better severity assessment using calibrated measurements and civil-engineering review.

## Academic integrity
Clearly identify what was built by the project team, which pretrained components were used, which dataset was used, and what work remains incomplete. Never present demo outputs as model predictions.
