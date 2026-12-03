from django.urls import path
from .views import ActiveJobListView, JobDescriptionListView
from .views import JobDescriptionUploadView


urlpatterns = [
    path(
        'upload/',
        JobDescriptionUploadView.as_view(),
        name='job-upload'
    ),
    path(
        'list/',
        JobDescriptionListView.as_view(),
        name='job-list'
    ),
    path("", ActiveJobListView.as_view(), name="active-jobs"),
]
