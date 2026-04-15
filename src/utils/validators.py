def validate_gpa(gpa: float):
    """Ensures GPA is within the standard 0.0 to 4.0 range."""
    if 0.0 <= gpa <= 4.0:
        return True
    return False