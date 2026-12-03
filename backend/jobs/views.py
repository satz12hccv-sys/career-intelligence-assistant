
from django.contrib.auth import get_user_model

from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status

from .models import Job, JobDescription
from .serializers import JobSerializer, JobDescriptionSerializer
from .jd_parser import parse_job_description



class JobDescriptionListView(ListAPIView):

    serializer_class = JobDescriptionSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return JobDescription.objects.all().order_by("-uploaded_at")


class JobDescriptionUploadView(APIView):

    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):

        serializer = JobDescriptionSerializer(
            data=request.data
        )

        if serializer.is_valid():

            # Get development user
            User = get_user_model()

            dev_user, created = User.objects.get_or_create(
                username="devuser",
                defaults={
                    "email": "devuser@example.com"
                }
            )

            # 1. Save Job Description
            job = serializer.save(user=dev_user)

            # 2. Get extracted JD text
            jd_text = job.extracted_text

            # 3. Extract required skills
            parsed_data = parse_job_description(jd_text)

            # 4. Prepare API response
            response_data = JobDescriptionSerializer(job).data

            # 5. Add extracted skills
            response_data.update(parsed_data)

            return Response(
                response_data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class ActiveJobListView(ListAPIView):

    serializer_class = JobSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):

        queryset = Job.objects.filter(
            is_active=True
        ).order_by("-created_at")

        location = self.request.query_params.get("location")

        if location:
            queryset = queryset.filter(
                location__icontains=location
            )

        return queryset
