from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .scoring import calculate_task_score


@csrf_exempt
def analyze_tasks(request):
    """
    POST API: /api/tasks/analyze/
    Accepts a list of tasks and returns sorted scored tasks
    """
    if request.method != "POST":
        return JsonResponse({"error": "Only POST allowed"}, status=405)

    try:
        tasks = json.loads(request.body.decode("utf-8"))
    except:
        return JsonResponse({"error": "Invalid JSON format"}, status=400)

    results = []

    for task in tasks:
        score, explanation = calculate_task_score(task)
        task["score"] = score
        task["explanation"] = explanation
        results.append(task)

    # Sort by score (desc)
    results.sort(key=lambda x: x["score"], reverse=True)

    return JsonResponse(results, safe=False)


@csrf_exempt
def suggest_tasks(request):
    """
    GET API: /api/tasks/suggest/
    Returns top 3 tasks based on scoring
    """
    example_tasks = [
        {
            "title": "Sample Task A",
            "due_date": "2025-12-30",
            "importance": 8,
            "estimated_hours": 2,
            "dependencies": []
        },
        {
            "title": "Urgent Bug Fix",
            "due_date": "2025-12-01",
            "importance": 10,
            "estimated_hours": 1,
            "dependencies": []
        },
        {
            "title": "Weekly Report",
            "due_date": "2025-12-05",
            "importance": 6,
            "estimated_hours": 3,
            "dependencies": []
        }
    ]

    results = []
    for task in example_tasks:
        score, explanation = calculate_task_score(task)
        task["score"] = score
        task["explanation"] = explanation
        results.append(task)

    results.sort(key=lambda x: x["score"], reverse=True)

    return JsonResponse(results[:3], safe=False)
