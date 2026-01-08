from django.shortcuts import render

def day_tasks(request):
    tasks = [
        {"title": "Завтрак", "time": "08:30", "completed": True, "category": "Быт"},
        {"title": "Прогулка с собакой", "time": "9:00", "completed": False, "category": "Быт"},
        {"title": "Прочтение книги", "time": "9:30", "completed": True, "category": "Развитие"},
        {"title": "Работа", "time": "10:00", "completed": False, "category": "Работа"},
        {"title": "Ужин", "time": "18:00", "completed": True, "category": "Быт"},
    ]

    return render(request, "planner/day_tasks.html", {"tasks":tasks})
