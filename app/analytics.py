import pandas as pd
import numpy as np
from .models import Task

def build_task_analytics(user_id):
    tasks = Task.query.filter_by(user_id=user_id).all()

    if not tasks:
        return {
            "total_tasks": 0,
            "completed_tasks": 0,
            "pending_tasks": 0,
            "completion_percentage": 0.0,
        }

    df = pd.DataFrame(
        [{"status": task.status, "priority": task.priority} for task in tasks]
    )

    total_tasks = int(len(df))
    completed_tasks = int((df["status"] == "Completed").sum())
    pending_tasks = int((df["status"] == "Pending").sum())
    completion_percentage = float(np.round((completed_tasks / total_tasks) * 100, 2)) if total_tasks else 0.0

    return {
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "completion_percentage": completion_percentage,
    }
