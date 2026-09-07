from django.urls import path 

from . import views

app_name = "polls"

urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    # path("about",views.about,name = "about"),
    # path("contact",views.contact,name = "contact"),
    # path("gallery",views.gallery,name = "gallery"),
    # path("result",views.result,name = "result"),
    # path("recipe",views.recipe,name = "recipe"),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
     path("<int:pk>/results/", views.ResultsView.as_view(), name="results"),
    path("<int:question_id>/vote/",views.vote,name = "vote"),
]