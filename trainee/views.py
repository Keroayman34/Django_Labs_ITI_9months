from django.shortcuts import get_object_or_404, redirect, render
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from .forms import TraineeForm
from .models import Trainee
from .serializers import TraineeSerializer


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


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticatedOrReadOnly])
def api_trainee_list_create(request):
    if request.method == "GET":
        trainees = Trainee.objects.all().order_by("-created_at")
        serializer = TraineeSerializer(trainees, many=True)
        return Response(serializer.data)

    serializer = TraineeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "PATCH", "DELETE"])
@permission_classes([IsAuthenticatedOrReadOnly])
def api_trainee_detail(request, pk):
    trainee = get_object_or_404(Trainee, pk=pk)

    if request.method == "GET":
        serializer = TraineeSerializer(trainee)
        return Response(serializer.data)

    if request.method == "PUT":
        serializer = TraineeSerializer(trainee, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == "PATCH":
        serializer = TraineeSerializer(trainee, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    trainee.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
