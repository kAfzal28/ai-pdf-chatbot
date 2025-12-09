from django import forms

class PDFUploadForm(forms.Form):
    file = forms.FileField()
    name = forms.CharField(max_length=255)
