from flask import Blueprint, jsonify, request
from app import db
from app.models import Task
from app.utils.validators import validate_task_payload

tasks_bp = Blueprint("tasks", __name__)


# ── Helpers ────────────────────────────────────────────────────────────────────

def success(data, status_code=200):
    return jsonify({"success": True, "data": data}), status_code


def error(message, status_code=400):
    return jsonify({"success": False, "error": message}), status_code


# ── CREATE ─────────────────────────────────────────────────────────────────────

@tasks_bp.route("", methods=["POST"])
def create_task():
    """Create a new task."""
    body = request.get_json(silent=True)
    if not body:
        return error("Request body must be valid JSON.", 400)

    issues = validate_task_payload(body, require_title=True)
    if issues:
        return error(issues, 422)

    task = Task(
        title       = body["title"].strip(),
        description = body.get("description", "").strip() or None,
        status      = body.get("status", "pending"),
        priority    = body.get("priority", "medium"),
    )
    db.session.add(task)
    db.session.commit()
    return success(task.to_dict(), 201)


# ── READ ALL ───────────────────────────────────────────────────────────────────

@tasks_bp.route("", methods=["GET"])
def get_tasks():
    """
    List all tasks with optional filters.
    Query params: status, priority, page (default 1), per_page (default 10)
    """
    status   = request.args.get("status")
    priority = request.args.get("priority")
    page     = request.args.get("page", 1, type=int)
    per_page = min(request.args.get("per_page", 10, type=int), 100)

    query = Task.query

    if status:
        if status not in Task.VALID_STATUSES:
            return error(f"Invalid status. Choices: {sorted(Task.VALID_STATUSES)}", 400)
        query = query.filter_by(status=status)

    if priority:
        if priority not in Task.VALID_PRIORITIES:
            return error(f"Invalid priority. Choices: {sorted(Task.VALID_PRIORITIES)}", 400)
        query = query.filter_by(priority=priority)

    paginated = query.order_by(Task.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    return success({
        "tasks":    [t.to_dict() for t in paginated.items],
        "total":    paginated.total,
        "page":     paginated.page,
        "per_page": paginated.per_page,
        "pages":    paginated.pages,
    })


# ── READ ONE ───────────────────────────────────────────────────────────────────

@tasks_bp.route("/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """Fetch a single task by ID."""
    task = db.session.get(Task, task_id)
    if not task:
        return error(f"Task with id={task_id} not found.", 404)
    return success(task.to_dict())


# ── UPDATE ─────────────────────────────────────────────────────────────────────

@tasks_bp.route("/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    """Full update — replace all mutable fields."""
    task = db.session.get(Task, task_id)
    if not task:
        return error(f"Task with id={task_id} not found.", 404)

    body = request.get_json(silent=True)
    if not body:
        return error("Request body must be valid JSON.", 400)

    issues = validate_task_payload(body, require_title=True)
    if issues:
        return error(issues, 422)

    task.title       = body["title"].strip()
    task.description = body.get("description", "").strip() or None
    task.status      = body.get("status", "pending")
    task.priority    = body.get("priority", "medium")
    db.session.commit()
    return success(task.to_dict())


@tasks_bp.route("/<int:task_id>", methods=["PATCH"])
def patch_task(task_id):
    """Partial update — only change provided fields."""
    task = db.session.get(Task, task_id)
    if not task:
        return error(f"Task with id={task_id} not found.", 404)

    body = request.get_json(silent=True)
    if not body:
        return error("Request body must be valid JSON.", 400)

    issues = validate_task_payload(body, require_title=False)
    if issues:
        return error(issues, 422)

    if "title" in body:
        task.title = body["title"].strip()
    if "description" in body:
        task.description = body["description"].strip() or None
    if "status" in body:
        task.status = body["status"]
    if "priority" in body:
        task.priority = body["priority"]

    db.session.commit()
    return success(task.to_dict())


# ── DELETE ─────────────────────────────────────────────────────────────────────

@tasks_bp.route("/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """Permanently delete a task."""
    task = db.session.get(Task, task_id)
    if not task:
        return error(f"Task with id={task_id} not found.", 404)

    db.session.delete(task)
    db.session.commit()
    return success({"message": f"Task {task_id} deleted successfully."})