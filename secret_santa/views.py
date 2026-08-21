from django.shortcuts import render, redirect
from scripts.generate_participants import generate_participants
from .forms import ParticipantForm, PartyInfoForm
from django.forms import formset_factory

def results(request):
    party_details = {
        "participants" : request.session.pop("participants", []),
        "party_info" : request.session.pop("party_info", {})
    }
    return render(request, 'secret_santa/results.html', {"party_details": party_details, "title": "Participants"})

def create_users(request):
    CreateUsersFormSet = formset_factory(ParticipantForm, extra=1)
    if request.method == "POST":
        formset = CreateUsersFormSet(request.POST)
        if formset.is_valid():
            participants = request.session.get("participants", [])
            for form in formset:
                participants.append(form.cleaned_data)
            request.session["participants"] = participants
            request.session.modified = True
            return redirect('secret_santa-party-details')
    else:
        formset = CreateUsersFormSet()
    return render(request, 'secret_santa/create_users.html', {"title": "Create Users", "formset" : formset})

def party_details(request):
    if request.method == "POST":
        form = PartyInfoForm(request.POST)
        if form.is_valid():
            party_info = {
                "party_name" : form.cleaned_data["party_name"],
                "party_date" : form.cleaned_data["party_date"].isoformat(),
                "party_time" : form.cleaned_data["party_time"].isoformat(),
                "party_location" : form.cleaned_data["party_location"]
            }
            request.session["party_info"] = party_info
            return redirect('secret_santa-results')
    else:
        form = PartyInfoForm()
    return render(request, 'secret_santa/party_details.html', {"title": "Party Details", "form" : form})