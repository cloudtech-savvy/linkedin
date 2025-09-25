from django.db import models

# Create your models here.
# models.py
from django.db import models

class Institution(models.Model):
    name = models.CharField(max_length=255)
    country = models.CharField(max_length=100, null=True, blank=True)
    openalex_id = models.CharField(max_length=100, unique=True)

class Author(models.Model):
    name = models.CharField(max_length=255)
    affiliation = models.ForeignKey(Institution, on_delete=models.SET_NULL, null=True)
    orcid_id = models.CharField(max_length=20, null=True, blank=True)
    openalex_id = models.CharField(max_length=100, unique=True)
    semantic_scholar_id = models.CharField(max_length=100, null=True, blank=True)

class Paper(models.Model):
    title = models.CharField(max_length=500)
    doi = models.CharField(max_length=100, unique=True, null=True, blank=True)
    publication_date = models.DateField()
    citation_count = models.IntegerField(default=0)
    authors = models.ManyToManyField(Author, related_name='papers')
    abstract = models.TextField(null=True, blank=True)
    openalex_id = models.CharField(max_length=100, unique=True)
