from django.urls import path

from . import views


urlpatterns = [
    path("", views.list_trainees, name="list_trainees"),
    path("add/", views.add_trainee, name="add_trainee"),
    path("<int:pk>/", views.trainee_detail, name="trainee_detail"),
    path("<int:pk>/update/", views.update_trainee, name="update_trainee"),
    path("<int:pk>/delete/", views.delete_trainee, name="delete_trainee"),
]
