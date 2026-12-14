"""Preliminary visual-priority heuristic; not an engineering safety assessment."""

def estimate_visual_priority(detections, image_width, image_height):
    """
    Estimate a simple visual-priority category from detections.

    This is only a prototype heuristic. Bounding-box area in a 2D image is
    affected by camera distance, angle, cropping, and perspective.
    """
    if not detections:
        return {
            "category": "No damage detected",
            "note": "No objects were returned by the detector."
        }

    image_area = max(1, image_width * image_height)
    largest_ratio = max(
        (max(0, d["width"]) * max(0, d["height"])) / image_area
        for d in detections
    )
    count = len(detections)

    if largest_ratio >= 0.12 or count >= 5:
        category = "High visual priority"
    elif largest_ratio >= 0.04 or count >= 2:
        category = "Medium visual priority"
    else:
        category = "Low visual priority"

    return {
        "category": category,
        "note": (
            "Heuristic based on image bounding-box area and detection count. "
            "It does not measure defect depth, structural condition, or actual risk."
        )
    }
