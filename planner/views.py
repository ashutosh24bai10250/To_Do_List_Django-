from datetime import timedelta
from django import forms
from django.db.models import F, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.timezone import localdate
from django.views.decorators.http import require_POST
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "category", "priority", "due", "notes"]
        widgets = {"due": forms.DateInput(format="%Y-%m-%d", attrs={"type":"date"}),
                   "notes": forms.Textarea(attrs={"rows":4})}


def board(request):
    today = localdate()
    tasks = Task.objects.all()
    total = tasks.count()
    finished = tasks.filter(done=True).count()
    filters = {"All": Q(), "Today": Q(due=today, done=False),
               "Upcoming": Q(due__gt=today, done=False),
               "Overdue": Q(due__lt=today, done=False), "Completed": Q(done=True)}
    active = request.GET.get("view", "All")
    query = request.GET.get("q", "").strip()
    rows = tasks.filter(filters.get(active, Q()))
    if query:
        rows = rows.filter(Q(title__icontains=query) | Q(notes__icontains=query)
                           | Q(category__icontains=query))
    return render(request, "board.html", {
        "tasks": rows.order_by("done", F("due").asc(nulls_last=True), "-pk"),
        "total": total, "finished": finished, "remaining": total - finished,
        "percent": round(100 * finished / total) if total else 0,
        "today": today, "filters": list(filters), "active": active, "q": query,
    })


def editor(request, pk=None):
    task = get_object_or_404(Task, pk=pk) if pk else None
    form = TaskForm(request.POST if request.method == "POST" else None, instance=task)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("board")
    return render(request, "editor.html", {"form": form, "task": task})


@require_POST
def toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.done = not task.done
    task.save(update_fields=["done"])
    return redirect("board", query=request.GET)


@require_POST
def delete(request, pk):
    get_object_or_404(Task, pk=pk).delete()
    return redirect("board")


@require_POST
def examples(request):
    if not Task.objects.exists():
        for title, category, priority, days, done in [
            ("Solve two array problems", "Study", "High", 0, False),
            ("Polish the GitHub README", "Work", "Medium", 1, False),
            ("Go for an evening walk", "Personal", "Low", 0, False),
            ("Review Django models", "Study", "Medium", 0, True),
            ("Update internship tracker", "Work", "High", 3, False),
        ]:
            Task.objects.create(title=title, category=category, priority=priority,
                                due=localdate() + timedelta(days=days), done=done)
    return redirect("board")
