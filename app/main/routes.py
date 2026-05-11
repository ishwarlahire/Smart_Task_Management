from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from ..models import Task
from ..analytics import build_task_analytics

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def home():
    return redirect(url_for("main.dashboard"))

@main_bp.route("/dashboard")
@login_required
def dashboard():
    tasks = Task.query.filter_by(user_id=current_user.id).order_by(Task.created_at.desc()).all()
    analytics = build_task_analytics(current_user.id)
    return render_template("dashboard.html", tasks=tasks, analytics=analytics)
