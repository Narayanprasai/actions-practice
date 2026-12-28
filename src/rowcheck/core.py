def compare_counts(source: int, target: int) -> str:
    """Return MATCH when both row counts are equal, otherwise MISMATCH."""
    if source < 0 or target < 0:
        raise ValueError("Row counts cannot be negative")
    return "MATCH" if source == target else "MISMATCH"
