# serializers.py
from rest_framework import serializers
from .models import Author, Paper, Institution

class InstitutionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Institution
        fields = "__all__"

class PaperSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paper
        fields = "__all__"

class AuthorSerializer(serializers.ModelSerializer):
    papers = PaperSerializer(many=True, read_only=True)
    class Meta:
        model = Author
        fields = "__all__"