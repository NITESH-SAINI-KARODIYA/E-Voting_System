from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Election, Candidate, Vote

@login_required
def elections(request):
    all_elections = Election.objects.all()
    return render(request, "voting/elections.html", {"elections": all_elections})

@login_required
def vote(request, election_id):
    election = get_object_or_404(Election, id=election_id)
    candidates = Candidate.objects.filter(election=election)

    # if user already voted, redirect to results
    if Vote.objects.filter(election=election, user=request.user).exists():
        return redirect("results", election_id=election.id)

    if request.method == "POST":
        candidate_id = request.POST.get("candidate")
        candidate = get_object_or_404(Candidate, id=candidate_id)
        Vote.objects.create(election=election, candidate=candidate, user=request.user)
        return redirect("results", election_id=election.id)

    return render(request, "voting/vote.html", {"election": election, "candidates": candidates})

@login_required
def results(request, election_id):
    election = get_object_or_404(Election, id=election_id)
    candidates = Candidate.objects.filter(election=election)

    results = []
    for c in candidates:
        results.append({"candidate": c, "votes": Vote.objects.filter(candidate=c).count()})

    return render(request, "voting/results.html", {"election": election, "results": results})
