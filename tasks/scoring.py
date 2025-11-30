from datetime import date, datetime

def calculate_task_score(task_data):
    """
    Calculates a priority score for a task.
    Higher score = Higher priority.
    """

    score = 0
    reasons = []

    today = date.today()

    # Extract fields safely
    title = task_data.get("title", "Untitled")
    due_date_raw = task_data.get("due_date")
    importance = int(task_data.get("importance", 5))
    estimated_hours = int(task_data.get("estimated_hours", 1))
    dependencies = task_data.get("dependencies", [])

    # Convert due_date to date object if needed
    if isinstance(due_date_raw, str):
        try:
            due_date = datetime.strptime(due_date_raw, "%Y-%m-%d").date()
        except:
            due_date = None
    else:
        due_date = due_date_raw

    # Urgency scoring
    if due_date is None:
        score -= 5
        reasons.append("No valid due date (reduced urgency).")
    else:
        days_left = (due_date - today).days
        if days_left < 0:
            score += 50
            reasons.append("Task is overdue (high urgency).")
        elif days_left <= 3:
            score += 30
            reasons.append("Due very soon (next 3 days).")
        elif days_left <= 7:
            score += 15
            reasons.append("Due within a week.")
        else:
            score += 5
            reasons.append("Due later (low urgency).")

    # Importance scoring
    score += importance * 5
    reasons.append(f"Importance weighted: {importance} × 5")

    # Effort scoring (quick wins)
    if estimated_hours <= 2:
        score += 10
        reasons.append("Quick task (<=2 hours) +10")

    # Dependencies scoring
    if dependencies:
        score += len(dependencies) * 5
        reasons.append(f"{len(dependencies)} dependencies impact priority.")

    explanation = f"Task '{title}': " + " ".join(reasons)
    return score, explanation
