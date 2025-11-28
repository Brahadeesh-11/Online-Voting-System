from django.contrib import admin
from .models import Candidate, Election, Vote

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'party', 'description', 'vote_count']

    def vote_count(self, obj):
        return Vote.objects.filter(candidate=obj).count()


@admin.register(Election)
class ElectionAdmin(admin.ModelAdmin):
    list_display = ['id', 'title']


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'election', 'candidate', 'timestamp']
