from django.urls import path

from . import views

urlpatterns = [
    # ex: /polls/
    path("", views.index, name="index"),
    path("renew/", views.renew, name="renew"),
    path("vote/", views.vote, name="vote"),
    path("auth/", views.authenticate, name="auth"),
    path("view/", views.detail, name="detail"),
]