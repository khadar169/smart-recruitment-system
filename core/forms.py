from django import forms
from .models import OfferLetter, FakeReport

class OfferGenerationForm(forms.ModelForm):
    class Meta:
        model = OfferLetter
        fields = ['candidate_name', 'company_name', 'role', 'salary', 'joining_date']
        widgets = {
            'joining_date': forms.DateInput(attrs={'type': 'date'}),
        }

class ReportFraudForm(forms.ModelForm):
    class Meta:
        model = FakeReport
        fields = ['company_name', 'email', 'offer_letter_text', 'scam_reason']
        widgets = {
            'offer_letter_text': forms.Textarea(attrs={'rows': 4}),
            'scam_reason': forms.Textarea(attrs={'rows': 4}),
        }
