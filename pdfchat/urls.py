from django.urls import path
from . import views

app_name = "pdfchat"

urlpatterns = [
    path("", views.upload_pdf_view, name="upload"),
    path("pdfs/", views.pdf_list_view, name="pdf_list"),
    path("chat/<int:pdf_id>/", views.chat_view, name="chat"),
]
