from django.db import models
from django.contrib.auth.models import User

class Candidate(models.Model):
    name = models.CharField(max_length=255)
    party = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    votes = models.IntegerField(default=0)   # ← ADD THIS

    def __str__(self):
        return self.name


class Election(models.Model):
    title = models.CharField(max_length=255)
    candidates = models.ManyToManyField(Candidate)

    def __str__(self):
        return self.title


class Vote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    election = models.ForeignKey(Election, on_delete=models.CASCADE)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
