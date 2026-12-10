from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ['name', 'email', 'department', 'year', 'skills']

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter your name'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter your email'
            }),
            'department': forms.TextInput(attrs={
                'placeholder': 'Enter your department'
            }),
            'year': forms.NumberInput(attrs={
                'placeholder': 'Enter your year',
                'min': 1,
                'max': 5
            }),
            'skills': forms.TextInput(attrs={
                'placeholder': 'Example: Python, Java, HTML, CSS'
            })
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if len(name) < 3:
            raise forms.ValidationError(
                "Name must contain at least 3 characters."
            )

        return name

    def clean_year(self):
        year = self.cleaned_data['year']

        if year < 1 or year > 5:
            raise forms.ValidationError(
                "Enter a valid college year (1 to 5)."
            )

        return year
