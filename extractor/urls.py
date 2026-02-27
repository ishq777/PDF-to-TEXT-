from django.urls import path
from .views import upload_pdf, history

urlpatterns = [
    path("", upload_pdf, name="upload_pdf"),
    path("history/", history, name="history"),
]