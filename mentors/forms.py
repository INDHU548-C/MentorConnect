from django import forms


class MentorLoginForm(forms.Form):

    email = forms.EmailField(
        required=True,
        error_messages={
            'required': 'Please enter your email address.',
            'invalid': 'Enter a valid email address.'
        },
        widget=forms.EmailInput(attrs={
            'placeholder': 'Enter mentor email'
        })
    )

    password = forms.CharField(
        required=True,
        min_length=8,
        error_messages={
            'required': 'Please enter your password.',
            'min_length': 'Password must contain at least 8 characters.'
        },
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter password'
        })
    )

    def clean_email(self):
        return self.cleaned_data['email'].strip().lower()