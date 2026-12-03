
from django.contrib.auth import get_user_model

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status
from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny

from .serializers import ResumeSerializer
from .models import Resume
from .matching import calculate_match_score, calculate_job_match
from .resume_parser import parse_resume

from jobs.models import JobDescription

from config.llm_service import generate_match_explanation


class ResumeListView(ListAPIView):

    serializer_class = ResumeSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Resume.objects.filter(
            user__username="devuser"
        ).order_by("-uploaded_at")


class ResumeUploadView(APIView):

    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):

        serializer = ResumeSerializer(data=request.data)

        if serializer.is_valid():

            User = get_user_model()

            dev_user, created = User.objects.get_or_create(
                username="devuser",
                defaults={
                    "email": "devuser@example.com"
                }
            )

            # 1. Save uploaded resume
            resume = serializer.save(user=dev_user)

            # 2. Get extracted resume text
            resume_text = resume.extracted_text

            # 3. Parse resume text
            parsed_data = parse_resume(resume_text)

            # 4. Prepare API response
            response_data = ResumeSerializer(resume).data

            response_data["resume_id"] = resume.id
            response_data.update(parsed_data)

            return Response(
                response_data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class ResumeJobMatchView(APIView):

    def post(self, request):

        resume_id = request.data.get("resume_id")
        job_id = request.data.get("job_description_id")

        if not resume_id or not job_id:
            return Response(
                {
                    "error": "resume_id and job_description_id are required."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            resume = Resume.objects.get(id=resume_id)
            job = JobDescription.objects.get(id=job_id)

        except Resume.DoesNotExist:
            return Response(
                {"error": "Resume not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        except JobDescription.DoesNotExist:
            return Response(
                {"error": "Job Description not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        if not resume.extracted_text or not job.extracted_text:
            return Response(
                {"error": "Resume or Job Description text is empty."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 1. Perform existing rule-based matching
        result = calculate_job_match(
            resume.extracted_text,
            job.extracted_text
        )

        # 2. Prepare existing matching response
        response_data = {
            "resume_id": resume.id,
            "job_description_id": job.id,
            "job_title": job.title,
            "company_name": job.company_name,
            **result
        }

        # 3. Generate AI explanation
        try:
            ai_explanation = generate_match_explanation(
                response_data
            )

            response_data["ai_explanation"] = ai_explanation

        except Exception as error:
            print("GenAI explanation failed:", error)

            response_data["ai_explanation"] = None

        # 4. Return matching result with AI explanation
        return Response(
            response_data,
            status=status.HTTP_200_OK
        )


class ResumeMatchView(APIView):

    def post(self, request):

        resume_id = request.data.get("resume_id")
        required_skills = request.data.get("required_skills", [])

        if not resume_id:
            return Response(
                {"error": "resume_id is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not isinstance(required_skills, list):
            return Response(
                {"error": "required_skills must be a list."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            resume = Resume.objects.get(id=resume_id)

        except Resume.DoesNotExist:
            return Response(
                {"error": "Resume not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        if not resume.extracted_text:
            return Response(
                {"error": "No extracted text is available."},
                status=status.HTTP_400_BAD_REQUEST
            )

        result = calculate_match_score(
            resume.extracted_text,
            required_skills
        )

        return Response(
            {
                "resume_id": resume.id,
                **result
            },
            status=status.HTTP_200_OK
        )
