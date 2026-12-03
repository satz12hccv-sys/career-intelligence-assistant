from django.urls import path
from .views import ResumeListView, ResumeUploadView
from .views import ResumeJobMatchView,ResumeMatchView

urlpatterns = [
    path('upload/', ResumeUploadView.as_view(), name='resume-upload'),
    path("match/", ResumeMatchView.as_view(), name="resume-match"),
    path(
    'list/',
    ResumeListView.as_view(),
    name='resume-list'
),
      path(
        'job-match/',
        ResumeJobMatchView.as_view(),
        name='resume-job-match'
    ),

]
