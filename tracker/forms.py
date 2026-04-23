from django import forms
from django.contrib.auth.models import User
from .models import Profile, DailyLog

class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    height = forms.FloatField()
    weight = forms.FloatField()
    age = forms.IntegerField()
    gender = forms.ChoiceField(choices=Profile.GENDER_CHOICES)
    activity_level = forms.ChoiceField(choices=Profile.ACTIVITY_CHOICES)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

class DailyLogForm(forms.ModelForm):
    class Meta:
        model = DailyLog
        fields = ['food_name', 'food_weight', 'calories']