from rest_framework import serializers
from .models import Job



from rest_framework import serializers
from .models import JobDescription


class JobDescriptionSerializer(serializers.ModelSerializer):

    class Meta:
        model = JobDescription
        fields = [
            'id',
            'title',
            'company_name',
            'file',
            'extracted_text',
            'uploaded_at'
        ]
        read_only_fields = [
            'id',
            'extracted_text',
            'uploaded_at'
        ]


class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = [
            "id",
            "title",
            "company",
            "location",
            "description",
            "required_skills",
            "created_at",
        ]
