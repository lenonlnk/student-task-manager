from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from accounts.models import Profile


class SignUpForm(UserCreationForm):
    """Registration form: username, e-mail and password (validated twice)."""

    email = forms.EmailField(required=True, help_text="Used only to identify your account. We never send spam.")

    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ("username", "email")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if get_user_model().objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this e-mail address already exists.")
        return email


class ProfileForm(forms.ModelForm):
    """Personal Kanban policy settings."""

    class Meta:
        model = Profile
        fields = ("wip_limit", "weekly_capacity_hours")
        widgets = {
            "wip_limit": forms.NumberInput(attrs={"min": 1, "max": 10}),
            "weekly_capacity_hours": forms.NumberInput(attrs={"min": 1, "max": 80}),
        }
