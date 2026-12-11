from django.urls import path
from . import views

urlpatterns = [
    path("", views.elections, name="elections"),
    path("<int:election_id>/vote/", views.vote, name="vote"),
    path("<int:election_id>/results/", views.results, name="results"),
]
