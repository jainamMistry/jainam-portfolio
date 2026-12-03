from django import forms

from .models import ContactMessage

_INPUT = "field"


class ContactForm(forms.ModelForm):
    # Honeypot: real visitors never see or fill this; bots usually do.
    website = forms.CharField(required=False, widget=forms.TextInput(attrs={
        "tabindex": "-1", "autocomplete": "off", "aria-hidden": "true",
    }))

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"class": _INPUT, "autocomplete": "name", "placeholder": "Your name"}),
            "email": forms.EmailInput(attrs={"class": _INPUT, "autocomplete": "email", "placeholder": "you@company.com"}),
            "subject": forms.TextInput(attrs={"class": _INPUT, "placeholder": "What's this about?"}),
            "message": forms.Textarea(attrs={"class": _INPUT, "rows": 5, "placeholder": "Tell me about the role or project…"}),
        }

    def clean_name(self):
        return self.cleaned_data["name"].strip()

    def clean_message(self):
        msg = self.cleaned_data["message"].strip()
        if len(msg) < 10:
            raise forms.ValidationError("Please write at least 10 characters.")
        return msg

    def clean(self):
        data = super().clean()
        if data.get("website"):
            raise forms.ValidationError("Spam detected.")
        return data
