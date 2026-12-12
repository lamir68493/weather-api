from django.http import HttpResponse
from django.urls import path, include

urlpatterns = [
    # path("", include("core.urls")),
    path("", lambda request: HttpResponse("Server is running!")),
]
