# Dataset folder

Keep downloaded datasets here locally, but do not commit large datasets to GitHub.

Possible starting point: RDD2022 (Road Damage Dataset 2022).
- Find the official dataset/repository and download instructions.
- Read the dataset licence and permitted-use terms.
- Preserve the original annotations.
- Record the exact subset, split, and source in your report.
- Do not mix training, validation, and test images.
- Avoid using test images during model training or tuning.

Expected YOLO detection layout after conversion:
```text
data/processed/
├── images/
│   ├── train/
│   ├── val/
│   └── test/
└── labels/
    ├── train/
    ├── val/
    └── test/
```

Each label text file should contain one object per line:
`class_id x_center y_center width height`
Coordinates are normalized to 0–1. Verify class IDs and annotation conversion carefully.
