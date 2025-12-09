from django.db import models
from django.contrib.auth.models import User


class UploadedPDF(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    file = models.FileField(upload_to="pdfs/")
    name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class PDFDocument(models.Model):
    pdf = models.OneToOneField(UploadedPDF, on_delete=models.CASCADE, related_name="document")
    full_text = models.TextField()
    page_count = models.IntegerField(default=0)

    def __str__(self):
        return f"Document for {self.pdf.name}"


class TextChunk(models.Model):
    pdf = models.ForeignKey(UploadedPDF, on_delete=models.CASCADE, related_name="chunks")
    chunk_index = models.IntegerField()
    text = models.TextField()
    embedding = models.JSONField(null=True, blank=True)
    page_number = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"Chunk {self.chunk_index} of {self.pdf.name}"


class ChatMessage(models.Model):
    ROLE_CHOICES = (
        ("user", "User"),
        ("bot", "Bot"),
    )

    pdf = models.ForeignKey(UploadedPDF, on_delete=models.CASCADE, related_name="messages")
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.role}] {self.text[:30]}..."
