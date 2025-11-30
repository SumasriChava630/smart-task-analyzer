# tasks/views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime

from .scoring import compute_priority_score


def _make_temp_from_dict(d):
    """
    Helper to create a small object with attributes for scoring.py compatibility.
    """
    class Temp:
        pass

    temp = Temp()
    temp.title = d.get("title")
    temp.due_date = d.get("due_date")
    temp.importance = d.get("importance", 5)
    temp.estimated_hours = d.get("estimated_hours", 1)
    temp.depends_on = d.get("depends_on", []) or []
    return temp


@api_view(["POST"])
def analyze_tasks(request):
    """
    POST /api/tasks/analyze/?strategy=smart
    Body: { "tasks": [ {title, due_date, estimated_hours, importance, depends_on?}, ... ] }
    """
    tasks = request.data.get("tasks", [])
    strategy = request.GET.get("strategy", "smart")

    results = []

    for t in tasks:
        title = t.get("title", "<no-title>")
        due_date = t.get("due_date")

        # validate date format if provided (accept empty)
        if due_date:
            try:
                # accept yyyy-mm-dd string
                if isinstance(due_date, str):
                    datetime.strptime(due_date, "%Y-%m-%d").date()
            except Exception:
                return Response(
                    {"error": f"Invalid date format for task '{title}'. Use YYYY-MM-DD."},
                    status=status.HTTP_400_BAD_REQUEST
                )

        temp = _make_temp_from_dict(t)
        score, explanation = compute_priority_score(temp, strategy=strategy)

        results.append({
            "title": title,
            "due_date": due_date,
            "estimated_hours": t.get("estimated_hours", 1),
            "importance": t.get("importance", 5),
            "score": score,
            "explanation": explanation
        })

    results.sort(key=lambda x: x["score"], reverse=True)
    return Response({"tasks": results}, status=status.HTTP_200_OK)


@api_view(["POST"])
def suggest_tasks(request):
    """
    POST /api/tasks/suggest/?strategy=smart
    Body: { "tasks": [...] }
    Returns top 3 suggestions (by score)
    """
    tasks = request.data.get("tasks", [])
    strategy = request.GET.get("strategy", "smart")

    if not tasks:
        return Response({"error": "No tasks provided"}, status=status.HTTP_400_BAD_REQUEST)

    scored = []
    for t in tasks:
        title = t.get("title", "<no-title>")
        due_date = t.get("due_date")
        if due_date:
            try:
                if isinstance(due_date, str):
                    datetime.strptime(due_date, "%Y-%m-%d").date()
            except Exception:
                return Response(
                    {"error": f"Invalid date format for task '{title}'. Use YYYY-MM-DD."},
                    status=status.HTTP_400_BAD_REQUEST
                )

        temp = _make_temp_from_dict(t)
        score, explanation = compute_priority_score(temp, strategy=strategy)

        scored.append({
            "title": title,
            "due_date": due_date,
            "estimated_hours": t.get("estimated_hours", 1),
            "importance": t.get("importance", 5),
            "score": score,
            "explanation": explanation
        })

    # sort and return top 3
    scored.sort(key=lambda x: x["score"], reverse=True)
    suggestions = scored[:3]

    return Response({"suggestions": suggestions}, status=status.HTTP_200_OK)
