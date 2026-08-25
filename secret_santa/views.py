import io
import csv
from django.shortcuts import render, redirect
from django.contrib import messages
from django.forms import formset_factory
from django.core.mail import send_mail
from scripts.generate_participants import generate_participants
from scripts.secret_santa_algorithm import secret_santa_algorithm
from .forms import ParticipantForm, PartyInfoForm, UploadParticipantForm, GenerateParticipantForm

def results(request):
    participants = request.session.pop("participants", [])
    party_info = request.session.pop("party_info", {})
    results_data = []
    for giver, receiver in secret_santa_algorithm(participants):
        raw_wishlist = receiver.get("gift_ideas", "")
        
        wishlist_list = [item.strip() for item in raw_wishlist.split(',') if item.strip()]

        results_data.append({
            "giver": giver["full_name"],
            "giver_email": giver["email"],
            "receiver": receiver["full_name"],
            "receiver_email": receiver["email"],
            "receiver_wishlist": wishlist_list
        })

        party_name = party_info.get("party_name", "Secret Santa")
        party_date = party_info.get("party_date", "")
        party_time = party_info.get("party_time", "")
        party_location = party_info.get("party_location", "")
        subject = f"Secret Santa Party - {party_name}"
        message = (
            f"Hi {giver['full_name']}!\n\n"
            f"You are the Secret Santa for {receiver['full_name']}!\n"
            f"No gift idea? Check wishlist {raw_wishlist if raw_wishlist else 'No specific wishes'}\n\n"
            f"Party Details\n"
            f"- Date {party_date} at {party_time}\n"
            f"- Location {party_location}\n\n"
            f"Have fun!"
        )
        from_email = party_info.get("party_host_email")
        recipient_list = [giver["email"]]
        send_mail(
            subject=subject,
            message=message,
            from_email=from_email,
            recipient_list=recipient_list,
            fail_silently=False
        )

    party_details = {
        "participants": results_data,
        "party_info": party_info
    }
    return render(request, 'secret_santa/results.html', {"party_details": party_details, "title": "Participants"})

def create_users(request):
    CreateUsersFormSet = formset_factory(ParticipantForm, extra=1)
    
    if request.method == "POST":
        if "manual-input" in request.POST:
            formset = CreateUsersFormSet(request.POST)
            if formset.is_valid():
                participants = request.session.get("participants", [])
                for form in formset:
                    if form.cleaned_data:
                        participants.append(form.cleaned_data)
                request.session["participants"] = participants
                request.session.modified = True
                return redirect('secret_santa-party-details')

        elif "file_input" in request.POST:
            file_form = UploadParticipantForm(request.POST, request.FILES)
            if file_form.is_valid():
                uploaded_file = file_form.cleaned_data['upload_file']
                
                if not uploaded_file.name.endswith('.csv'):
                    messages.error(request, "Please upload a valid CSV file.")
                    return redirect('secret_santa-create-users')

                file_data = uploaded_file.read().decode('utf-8')
                io_string = io.StringIO(file_data)
                reader = csv.DictReader(io_string)
                
                fieldnames = [field.lower().strip() for field in (reader.fieldnames or [])]
                required_fields = {'full_name', 'email'}

                if not required_fields.issubset(set(fieldnames)):
                    messages.error(request, "File required column names 'full_name' and 'email'")
                    return redirect('secret_santa-create-users')
                
                participants = request.session.get("participants", [])
                for row in reader:
                    row_clean = {k.lower().strip(): v.strip() for k, v in row.items() if k}
                    participants.append({
                        "full_name": str(row_clean.get("full_name", "")),
                        "email": str(row_clean.get("email", "")),
                        "gift_ideas": str(row_clean.get("gift_ideas", ""))
                    })
                request.session["participants"] = participants
                request.session.modified = True
                return redirect('secret_santa-party-details')

        elif "generate_input" in request.POST:
            generate_form = GenerateParticipantForm(request.POST)
            if generate_form.is_valid():
                participants = request.session.get("participants", [])
                
                generated_data = generate_participants(generate_form.cleaned_data["number"])
                
                if isinstance(generated_data, list):
                    participants.extend(generated_data)
                else:
                    participants.append(generated_data)
                    
                request.session["participants"] = participants
                request.session.modified = True
                return redirect('secret_santa-party-details')

    formset = CreateUsersFormSet()
    file_form = UploadParticipantForm()
    generate_form = GenerateParticipantForm()
    return render(request, 'secret_santa/create_users.html', {
        "title": "Create Users", 
        "formset": formset, 
        "file_form": file_form, 
        "generation_form": generate_form
    })

def party_details(request):
    if request.method == "POST":
        form = PartyInfoForm(request.POST)
        if form.is_valid():
            party_info = {
                "party_name" : form.cleaned_data["party_name"],
                "party_host_email" : form.cleaned_data["party_host_email"],
                "party_date" : form.cleaned_data["party_date"].isoformat(),
                "party_time" : form.cleaned_data["party_time"].isoformat(),
                "party_location" : form.cleaned_data["party_location"]
            }
            request.session["party_info"] = party_info
            return redirect('secret_santa-results')
    else:
        form = PartyInfoForm()
    return render(request, 'secret_santa/party_details.html', {"title": "Party Details", "form" : form})