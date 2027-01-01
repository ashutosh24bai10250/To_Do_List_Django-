from django.urls import path
from . import views

urlpatterns = [
    path("", views.board, name="board"),
    path("new/", views.editor, name="new"),
    path("<int:pk>/edit/", views.editor, name="edit"),
    path("<int:pk>/toggle/", views.toggle, name="toggle"),
    path("<int:pk>/delete/", views.delete, name="delete"),
    path("examples/", views.examples, name="examples"),
]
