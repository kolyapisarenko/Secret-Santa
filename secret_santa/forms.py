from django import forms
from .models import Participant, PartyInfo

class ParticipantForm(forms.Form):
    full_name = forms.CharField(max_length=70, required=True)
    email = forms.EmailField(max_length=254, required=True)
    gift_ideas = forms.CharField(
        label="Gift ideas", 
        widget=forms.Textarea(attrs={'rows': 2}), 
        required=False
    )
    
class UploadParticipantForm(forms.Form):
    upload_file = forms.FileField(label="Upload file")

class GenerateParticipantForm(forms.Form):
    number = forms.IntegerField()

class PartyInfoForm(forms.Form):
    party_name = forms.CharField(max_length=100, required=True)
    party_host_email = forms.EmailField(max_length=254, required=True)
    party_date = forms.DateField(required=True, widget=forms.SelectDateWidget)
    party_time = forms.TimeField(required=True, widget=forms.TimeInput(format='%H:%M'))
    party_location = forms.CharField(max_length=200, required=True)
