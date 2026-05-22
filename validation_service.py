def validate_blog(data):
    errors = []

    if not data.get("title"):
        errors.append("Title is required.")
    
    if not data.get("content"):
        errors.append("Content is required")

    return errors