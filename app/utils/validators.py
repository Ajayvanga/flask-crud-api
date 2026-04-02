from app.models import Task


def validate_task_payload(body: dict, require_title: bool = True):
    """
    Validate incoming task payload.
    Returns an error message string, or None if everything is valid.
    """
    if require_title:
        if "title" not in body:
            return "'title' is required."
        if not isinstance(body["title"], str) or not body["title"].strip():
            return "'title' must be a non-empty string."
        if len(body["title"]) > 120:
            return "'title' must be 120 characters or fewer."
    else:
        if "title" in body:
            if not isinstance(body["title"], str) or not body["title"].strip():
                return "'title' must be a non-empty string."
            if len(body["title"]) > 120:
                return "'title' must be 120 characters or fewer."

    if "description" in body and body["description"] is not None:
        if not isinstance(body["description"], str):
            return "'description' must be a string."

    if "status" in body:
        if body["status"] not in Task.VALID_STATUSES:
            return f"'status' must be one of: {sorted(Task.VALID_STATUSES)}."

    if "priority" in body:
        if body["priority"] not in Task.VALID_PRIORITIES:
            return f"'priority' must be one of: {sorted(Task.VALID_PRIORITIES)}."

    return None