from django.contrib import admin
from .models import Candidate
from .models import CandidateVote

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'photo')
    list_filter = ('category',)
    search_fields = ('name', 'category')


@admin.register(CandidateVote)
class CandidateVoteAdmin(admin.ModelAdmin):
    list_display = ('candidate_name', 'category', 'vote_count')
    search_fields = ('candidate_name', 'category')