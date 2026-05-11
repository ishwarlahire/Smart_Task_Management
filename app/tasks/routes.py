from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user
from ..extensions import db
from ..models import Task
from ..analytics import build_task_analytics
from .. import socketio

tasks_bp = Blueprint("tasks", __name__)

def task_to_dict(task):
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "priority": task.priority,
        "status": task.status,
        "created_at": task.created_at.strftime("%Y-%m-%d %H:%M:%S"),
    }

@tasks_bp.route("/api", methods=["GET"])
@login_required
def get_tasks():
    tasks = Task.query.filter_by(user_id=current_user.id).order_by(Task.created_at.desc()).all()
    return jsonify([task_to_dict(task) for task in tasks]), 200

@tasks_bp.route("/api", methods=["POST"])
@login_required
def add_task():
    data = request.get_json(silent=True) or {}

    title = data.get("title", "").strip()
    if not title:
        return jsonify({"error": "Title is required"}), 400

    task = Task(
        title=title,
        description=data.get("description", "").strip(),
        priority=data.get("priority", "Medium"),
        status=data.get("status", "Pending"),
        user_id=current_user.id,
    )
    db.session.add(task)
    db.session.commit()

    socketio.emit("task_updated", {"message": "Task added", "task_id": task.id}, to=None)
    return jsonify({"message": "Task added successfully", "task": task_to_dict(task)}), 201

@tasks_bp.route("/api/<int:task_id>", methods=["PUT"])
@login_required
def update_task(task_id):
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first()
    if not task:
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json(silent=True) or {}
    task.title = data.get("title", task.title)
    task.description = data.get("description", task.description)
    task.priority = data.get("priority", task.priority)
    task.status = data.get("status", task.status)

    db.session.commit()
    socketio.emit("task_updated", {"message": "Task updated", "task_id": task.id}, to=None)
    return jsonify({"message": "Task updated successfully", "task": task_to_dict(task)}), 200

@tasks_bp.route("/api/<int:task_id>", methods=["DELETE"])
@login_required
def delete_task(task_id):
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first()
    if not task:
        return jsonify({"error": "Task not found"}), 404

    db.session.delete(task)
    db.session.commit()

    socketio.emit("task_updated", {"message": "Task deleted", "task_id": task_id}, to=None)
    return jsonify({"message": "Task deleted successfully"}), 200

@tasks_bp.route("/analytics", methods=["GET"])
@login_required
def analytics():
    return jsonify(build_task_analytics(current_user.id)), 200
