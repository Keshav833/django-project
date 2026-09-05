from django.urls import path 

from . import views

app_name = "polls"

urlpatterns = [
    path("",views.index,name = "index"),
    # path("about",views.about,name = "about"),
    # path("contact",views.contact,name = "contact"),
    # path("gallery",views.gallery,name = "gallery"),
    # path("result",views.result,name = "result"),
    # path("recipe",views.recipe,name = "recipe"),
    path("<int:question_id>/",views.detail,name = "detail"),
    path("<int:question_id>/results/",views.results,name = "results"),
    path("<int:question_id>/vote/",views.vote,name = "vote"),
]