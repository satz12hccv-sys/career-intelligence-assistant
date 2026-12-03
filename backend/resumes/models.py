
from pathlib import Path

import pdfplumber
from docx import Document

from django.conf import settings
from django.db import models


def extract_text_from_file(file_path):
    suffix = Path(file_path).suffix.lower()

    if suffix == ".pdf":
        with pdfplumber.open(file_path) as pdf:
            return "\n".join(
                page.extract_text() or ""
                for page in pdf.pages
            )

    elif suffix == ".docx":
        document = Document(file_path)
        return "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

    return ""


class Resume(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="resumes",
    )

    file = models.FileField(upload_to="resumes/")
    extracted_text = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        is_new = self._state.adding

        old_file_name = None
        if not is_new and self.pk:
            old_file_name = (
                type(self).objects
                .filter(pk=self.pk)
                .values_list("file", flat=True)
                .first()
            )

        super().save(*args, **kwargs)

        file_changed = is_new or old_file_name != self.file.name

        if file_changed and self.file:
            self.extracted_text = extract_text_from_file(
                self.file.path
            )

            super().save(update_fields=["extracted_text"])

    def __str__(self):
        return f"Resume #{self.pk} - {self.user}"
