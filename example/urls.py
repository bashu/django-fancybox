from django.urls import path
from django.views.generic import TemplateView

urlpatterns = [
    path("", TemplateView.as_view(template_name="homepage.html"), name="homepage"),
    path(
        "remote.html",
        TemplateView.as_view(template_name="remote.html"),
        name="remote.html",
    ),
]
