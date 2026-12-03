from django.db import models
from django.conf import settings

from resumes.models import extract_text_from_file

class JobDescription(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="job_descriptions"
    )

    title = models.CharField(max_length=255)

    company_name = models.CharField(
        max_length=255,
        blank=True
    )

    file = models.FileField(
        upload_to="job_descriptions/"
    )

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
        return self.title


class Job(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    description = models.TextField()
    required_skills = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} at {self.company}"
