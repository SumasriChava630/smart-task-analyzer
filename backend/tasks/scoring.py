# tasks/scoring.py
from datetime import datetime, date

def _get(task, key, default=None):
    """
    Helper that reads a field from either a dict-like or an object with attributes.
    """
    try:
        # dict-like
        return task.get(key, default)
    except Exception:
        # object-like
        return getattr(task, key, default)


def compute_priority_score(task, strategy="smart"):
    """
    Compute a normalized priority score (0-100).
    Inputs:
      - task: dict-like OR object with attributes (title, importance, estimated_hours, due_date, depends_on)
      - strategy: "smart" (default), "urgency", "importance", "effort", "balanced"

    Returns:
      (score_int, explanation_str)
    """

    # Read values (support both dict and object)
    title = _get(task, "title", "")
    importance = _get(task, "importance", 5) or 5
    hours = _get(task, "estimated_hours", 1) or 1
    due_date = _get(task, "due_date", None)
    depends = _get(task, "depends_on", []) or []

    # --- Urgency (0 - 10) ---
    urgency = 5.0
    if due_date:
        # Accept either date object or YYYY-MM-DD string
        try:
            if isinstance(due_date, str):
                due = datetime.strptime(due_date, "%Y-%m-%d").date()
            elif isinstance(due_date, datetime):
                due = due_date.date()
            elif isinstance(due_date, date):
                due = due_date
            else:
                due = None
        except Exception:
            due = None

        if due:
            today = datetime.now().date()
            days_left = (due - today).days
            if days_left <= 0:
                urgency = 10.0
            else:
                # gradually reduces urgency with time; scale to 0..10
                urgency = max(0.0, min(10.0, 10.0 - (days_left / 3.0)))
    # clamp
    urgency = float(max(0.0, min(10.0, urgency)))

    # --- Effort (1 - 10) ---
    # interpret hours into a 1-10 scale; cap to reasonable range
    try:
        effort = float(hours)
    except Exception:
        effort = 1.0
    # normalize: small hours = low effort number, large hours → high (cap to 10)
    effort = max(1.0, min(10.0, effort))

    # --- Dependency penalty (0 - 10) ---
    dep_penalty = min(10.0, len(depends) * 2.0)

    # --- Strategy weights (positive weights sum will be used) ---
    # weights for (urgency, importance, (inverse)effort, dep_penalty)
    if strategy == "urgency":
        w_u, w_i, w_e, w_d = 0.6, 0.2, 0.1, 0.1
    elif strategy == "importance":
        w_u, w_i, w_e, w_d = 0.2, 0.6, 0.1, 0.1
    elif strategy == "effort":
        w_u, w_i, w_e, w_d = 0.2, 0.2, 0.5, 0.1
    elif strategy == "balanced":
        w_u, w_i, w_e, w_d = 0.33, 0.33, 0.24, 0.10
    else:  # smart default
        w_u, w_i, w_e, w_d = 0.4, 0.4, 0.1, 0.1

    # --- Compute raw score on a roughly 0..10 scale ---
    # For effort we want higher score for lower effort: use (11 - effort) which maps effort 1..10 -> 10..1
    effort_contribution = (11.0 - effort)  # range 1..10
    raw = (w_u * urgency) + (w_i * float(importance)) + (w_e * effort_contribution) - (w_d * dep_penalty)

    # --- Normalize raw to 0..100 ---
    # Determine theoretical min and max given weights:
    # urgency in [0,10], importance in [1,10], effort_contribution in [1,10], dep_penalty in [0,10]
    max_raw = w_u * 10.0 + w_i * 10.0 + w_e * 10.0 - (w_d * 0.0)
    min_raw = w_u * 0.0 + w_i * 1.0 + w_e * 1.0 - (w_d * 10.0)
    # safety clamp if min_raw == max_raw (shouldn't happen)
    if abs(max_raw - min_raw) < 1e-6:
        norm = 0.0
    else:
        norm = (raw - min_raw) / (max_raw - min_raw)

    score_0_100 = max(0.0, min(1.0, norm)) * 100.0

    # Round nicely
    score = round(score_0_100, 1)

    # Explanation
    explanation = (
        f"Urgency={round(urgency,1)}, Importance={importance}, Effort={round(effort,1)}, "
        f"Dependencies={len(depends)}, Strategy={strategy}"
    )

    return score, explanation
