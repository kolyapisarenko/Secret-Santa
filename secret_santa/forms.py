from django import forms
from .models import Participant, PartyInfo

class ParticipantForm(forms.ModelForm):
    full_name = forms.CharField(max_length=70, required=True)
    email = forms.EmailField(max_length=254, required=True)
    gift_ideas = forms.JSONField(required=False)

    class Meta:
        model = Participant
        fields = ['full_name', 'email', 'gift_ideas']

class PartyInfoForm(forms.ModelForm):
    party_name = forms.CharField(max_length=100, required=True)
    party_date = forms.DateField(required=True, widget=forms.SelectDateWidget)
    party_time = forms.TimeField(required=True, widget=forms.TimeInput(format='%H:%M'))
    party_location = forms.CharField(max_length=200, required=True)

    class Meta:
        model = PartyInfo
        fields = ['party_name', 'party_date', 'party_time', 'party_location']