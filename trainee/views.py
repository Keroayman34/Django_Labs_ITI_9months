from django.shortcuts import get_object_or_404, redirect, render

from .forms import TraineeForm
from .models import Trainee


def list_trainees(request):
    trainees = Trainee.objects.all().order_by("-created_at")
    return render(request, "trainee/list.html", {"trainees": trainees})


def add_trainee(request):
    if request.method == "POST":
        form = TraineeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("trainee_list")
    else:
        form = TraineeForm()
    return render(request, "trainee/add.html", {"form": form})


def trainee_detail(request, pk):
    trainee = get_object_or_404(Trainee, pk=pk)
    return render(request, "trainee/detail.html", {"trainee": trainee})


def update_trainee(request, pk):
    trainee = get_object_or_404(Trainee, pk=pk)
    if request.method == "POST":
        form = TraineeForm(request.POST, request.FILES, instance=trainee)
        if form.is_valid():
            form.save()
            return redirect("trainee_list")
    else:
        form = TraineeForm(instance=trainee)
    return render(request, "trainee/update.html", {"form": form, "trainee": trainee})


def delete_trainee(request, pk):
    trainee = get_object_or_404(Trainee, pk=pk)
    if request.method == "POST":
        trainee.delete()
        return redirect("trainee_list")
    return render(request, "trainee/delete.html", {"trainee": trainee})
