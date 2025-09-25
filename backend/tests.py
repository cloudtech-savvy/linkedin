from django.test import TestCase

# Create your tests here.
# tasks.py
from celery import shared_task
from .api_clients import openalex_client, semantic_scholar_client
from .models import Author, Paper

@shared_task
def update_author_data(author_id):
    author = Author.objects.get(id=author_id)
    papers = openalex_client.get_works_by_author(author.openalex_id)
    for work in papers.get('results', []):
        paper, created = Paper.objects.get_or_create(
            openalex_id=work['id'],
            defaults={
                'title': work['title'],
                'publication_date': work.get('publication_date', None),
                'doi': work.get('doi', None),
            }
        )
        if paper.doi:
            ss_data = semantic_scholar_client.get_paper_by_doi(paper.doi)
            paper.abstract = ss_data.get('abstract', None)
            paper.citation_count = ss_data.get('citationCount', 0)
            paper.save()