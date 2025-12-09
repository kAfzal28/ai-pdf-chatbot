from django.shortcuts import render, redirect, get_object_or_404
from .models import UploadedPDF, PDFDocument, TextChunk, ChatMessage
from .forms import PDFUploadForm
from .utils import extract_text_from_pdf, chunk_text
from .ai_engine import retrieve_relevant_chunks, build_prompt, ask_llm


def upload_pdf_view(request):
    if request.method == "POST":
        form = PDFUploadForm(request.POST, request.FILES)
        if form.is_valid():
            pdf_file = form.cleaned_data["file"]
            name = form.cleaned_data["name"]

            uploaded = UploadedPDF.objects.create(
                file=pdf_file,
                name=name
            )

            text = extract_text_from_pdf(uploaded.file.path)

            pdf_doc = PDFDocument.objects.create(
                pdf=uploaded,
                full_text=text,
                page_count=0
            )

            chunks = chunk_text(text)

            for i, chunk in enumerate(chunks):
                TextChunk.objects.create(
                    pdf=uploaded,
                    chunk_index=i,
                    text=chunk,
                    embedding=None,
                    page_number=None
                )

            return redirect("pdfchat:pdf_list")

    else:
        form = PDFUploadForm()

    return render(request, "pdfchat/upload.html", {"form": form})


def pdf_list_view(request):
    pdfs = UploadedPDF.objects.all()
    return render(request, "pdfchat/pdf_list.html", {"pdfs": pdfs})


def chat_view(request, pdf_id):
    pdf = get_object_or_404(UploadedPDF, id=pdf_id)
    messages = ChatMessage.objects.filter(pdf=pdf)

    if request.method == "POST":
        question = request.POST.get("question")

        chunks = retrieve_relevant_chunks(pdf.document, question)

        prompt = build_prompt(chunks, question)

        reply = ask_llm(prompt)

        ChatMessage.objects.create(
            pdf=pdf,
            role="user",
            text=question
        )

        ChatMessage.objects.create(
            pdf=pdf,
            role="bot",
            text=reply
        )

        return redirect("pdfchat:chat", pdf_id=pdf.id)

    return render(request, "pdfchat/chat.html", {"pdf": pdf, "messages": messages})
