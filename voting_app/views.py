# voting_app/views.py

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.urls import reverse
from .models import Candidate, Vote, Election


def index(request):
    return render(request, 'voting_app/index.html')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created! You can log in now.')
            return redirect('voting_app:login')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = UserCreationForm()

    return render(request, 'voting_app/register.html', {'form': form})


@login_required(login_url='voting_app:login')
def vote_view(request):

    election = Election.objects.first()  # assuming one election
    if not election:
        return render(request, 'voting_app/error.html', {'msg': 'No election available!'})
    
    candidates = election.candidates.all()

    if request.method == 'POST':
        candidate_id = request.POST.get('candidate')

        # Check if user already voted in this election
        if Vote.objects.filter(user=request.user, election=election).exists():
            return render(request, 'voting_app/error.html', {
                'msg': 'You have already voted in this election!'
            })

        try:
            candidate = Candidate.objects.get(id=candidate_id)
        except Candidate.DoesNotExist:
            return render(request, 'voting_app/error.html', {'msg': 'Candidate not found!'})

        # Save the vote
        Vote.objects.create(
            user=request.user,
            election=election,
            candidate=candidate
        )

        messages.success(request, "Your vote has been submitted successfully.")
        return redirect('voting_app:success')

    return render(request, 'voting_app/vote.html', {
        'candidates': candidates,
        'election': election
    })

@login_required(login_url='voting_app:login')
def results(request):
    candidates = Candidate.objects.all().order_by('-votes')
    return render(request, 'voting_app/results.html', {'candidates': candidates})


def success(request):
    return render(request, 'voting_app/success.html')
