from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .models import Task


class TaskListView(ListView):
    model = Task
    template_name = "myapp/task_list.html"
    context_object_name = "tasks"


class TaskDetailView(DetailView):
    model = Task
    template_name = "myapp/task_detail.html"
    context_object_name = "task"


class TaskCreateView(CreateView):
    model = Task
    template_name = "myapp/task_form.html"
    fields = ["title", "description", "is_done"]
    success_url = reverse_lazy("task-list")


class TaskUpdateView(UpdateView):
    model = Task
    template_name = "myapp/task_form.html"
    fields = ["title", "description", "is_done"]
    success_url = reverse_lazy("task-list")


class TaskDeleteView(DeleteView):
    model = Task
    template_name = "myapp/task_confirm_delete.html"
    success_url = reverse_lazy("task-list")
