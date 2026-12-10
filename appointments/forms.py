from django import forms
from .models import Appointment, MentorProgress


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['mentor', 'date', 'time', 'message']

        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
            'message': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Enter your message'
            }),
        }


class MentorProgressForm(forms.ModelForm):
    class Meta:
        model = MentorProgress
        fields = ['student', 'mentor', 'goal', 'progress_percentage', 'status']

        widgets = {
            'goal': forms.TextInput(attrs={
                'placeholder': 'Enter learning goal'
            }),
            'progress_percentage': forms.NumberInput(attrs={
                'min': 0,
                'max': 100
            }),
        }

    def clean_progress_percentage(self):
        value = self.cleaned_data['progress_percentage']

        if value < 0 or value > 100:
            raise forms.ValidationError(
                'Progress must be between 0 and 100.'
            )

        return value