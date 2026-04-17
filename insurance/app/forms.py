from django import forms
from .models import Agents

class AgentForm(forms.ModelForm):
    class Meta:
        model = Agents
        fields = [
            'first_name',  'email', 'dob', 'address', 
            'designation', 'joining_date', 'salary', 'location', 'phone_number','profile_photo'
        ]

    # Custom validation (if needed)
    def clean_phone_number(self):
        phone_number = self.cleaned_data.get('phone_number')
        if not phone_number.isdigit():
            raise forms.ValidationError("Phone number should only contain digits.")
        return phone_number

# forms.py
# forms.py
from django import forms
from .models import Campaign

class CampaignForm(forms.ModelForm):
    class Meta:
        model = Campaign
        fields = ['campaign_name', 'agent', 'location', 'campaign_time', 'campaign_date', 'profile_photo']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['agent'].queryset = Agents.objects.filter(is_active=True)
        self.fields['agent'].widget.attrs.update({'class': 'form-select', 'multiple': 'multiple'})

# forms.py
from django import forms
from .models import Client

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = [
            'name', 'phone', 'address', 'age', 'dob', 'profession',
            'qualification', 'annual_income', 'aadhar_card', 'pan_card',
            'income_level', 'presence_of_kids', 'email', 'marital_status',
            'source_of_info', 'preferred_contact_time', 'interests', 'remarks','profile_photo'
        ]


from django import forms
from .models import UserProfile

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['name', 'phone', 'dob', 'age']

from django import forms
from .models import Client  # Replace with your actual model

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'phone', 'address', 'age', 'dob', 'profession']

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if len(phone) < 10:
            raise forms.ValidationError('Phone number must be at least 10 digits.')
        if Client.objects.filter(phone=phone).exists():
            raise forms.ValidationError('This phone number is already registered.')
        return phone


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = '__all__'

    def clean_aadhar_card(self):
        aadhar_card = self.cleaned_data.get('aadhar_card')
        if not aadhar_card:
            raise forms.ValidationError("Aadhar card cannot be empty.")
        if Client.objects.filter(aadhar_card=aadhar_card).exists():
            raise forms.ValidationError("This Aadhar card is already in use.")
        return aadhar_card


# forms.py
from django import forms
from .models import Campaign

class CampaignFilterForm(forms.Form):
    # Optionally add filters if needed, e.g., by date or location
    location = forms.CharField(required=False)
    campaign_time = forms.TimeField(required=False)




