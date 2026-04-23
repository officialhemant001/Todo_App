from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.utils.timezone import now
from .models import Task


# 📊 Dashboard
def dashboard(request):
    total = Task.objects.count()
    completed = Task.objects.filter(completed=True).count()
    pending = Task.objects.filter(completed=False).count()

    return render(request, "todo/dashboard.html", {
        "total": total,
        "completed": completed,
        "pending": pending
    })


# 📋 List + Search + Filter (COMBINED 🔥)
def task_list(request):
    query = request.GET.get("q", "")
    status = request.GET.get("status", "")

    tasks = Task.objects.all()

    if query:
        tasks = tasks.filter(title__icontains=query)

    if status == "completed":
        tasks = tasks.filter(completed=True)
    elif status == "pending":
        tasks = tasks.filter(completed=False)

    return render(request, "todo/task_list.html", {
        "tasks": tasks,
        "query": query,
        "status": status
    })


# ➕ Create
def task_create(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        due_date = request.POST.get("due_date") or None

        if title:
            Task.objects.create(
                title=title,
                description=description,
                due_date=due_date
            )
            return redirect('todo:task_list')

    return render(request, "todo/task_form.html")


# ✏️ Update
def task_update(request, pk):
    task = get_object_or_404(Task, id=pk)

    if request.method == "POST":
        task.title = request.POST.get("title", "").strip()
        task.description = request.POST.get("description", "").strip()
        task.completed = request.POST.get("completed") == "on"
        task.due_date = request.POST.get("due_date") or None

        task.save()
        return redirect('todo:task_list')

    return render(request, "todo/task_form.html", {"task": task})


# ❌ Delete
def task_delete(request, pk):
    task = get_object_or_404(Task, id=pk)

    if request.method == "POST":
        task.delete()
        return redirect('todo:task_list')

    return render(request, "todo/task_confirm_delete.html", {"task": task})


# ✅ Toggle Complete (AJAX friendly)
def toggle_complete(request, pk):
    task = get_object_or_404(Task, id=pk)
    task.completed = not task.completed
    task.save()
    return redirect('todo:task_list')


# 🗑️ Bulk Delete
def bulk_delete(request):
    if request.method == "POST":
        ids = request.POST.getlist("task_ids")
        Task.objects.filter(id__in=ids).delete()

    return redirect('todo:task_list')


# ⏰ Overdue Tasks
def overdue_tasks(request):
    tasks = Task.objects.filter(
        due_date__lt=now(),
        completed=False
    )

    return render(request, "todo/task_list.html", {"tasks": tasks})


# ⚡ Mark All Complete
def mark_all_complete(request):
    Task.objects.filter(completed=False).update(completed=True)
    return redirect('todo:task_list')