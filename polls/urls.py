from django.urls import path
from . import views

urlpatterns= [
    path("",views.index, name="index"),
    path("test",views.test,name="test"),
    path("<int:question_id>/",views.detail,name="detail"),
    path("<int:question_id>/results/",views.result,name="result"),
    path("<int:question_id>/vote/",views.vote,name="vote"),

]