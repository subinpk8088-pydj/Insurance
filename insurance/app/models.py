from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
class Agents(models.Model):
    # Personal Details
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True)
    first_name = models.CharField(max_length=100)
    username = models.CharField(max_length=150, blank=True, null=True)
    email = models.EmailField(unique=True)
    dob = models.DateField()
    address = models.TextField()
    profile_photo = models.ImageField(upload_to='profile_photos/', null=True, blank=True) 
    
    # Professional Details
    designation = models.CharField(max_length=100)
    joining_date = models.DateField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.first_name} ({self.designation})"


# models.py
# models.py
from django.db import models

class Client(models.Model):
    agent = models.ForeignKey(Agents, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    age = models.PositiveIntegerField()
    dob = models.DateField()
    profession = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    annual_income = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True)
    aadhar_card = models.CharField(max_length=12, unique=True, null=False)
    pan_card = models.CharField(max_length=10, unique=True)
    income_level = models.CharField(max_length=50)
    presence_of_kids = models.BooleanField(default=False)
    email = models.EmailField(unique=True)
    marital_status = models.CharField(max_length=10, choices=[('single', 'Single'), ('married', 'Married'), ('divorced', 'Divorced')])
    source_of_info = models.CharField(max_length=100)
    preferred_contact_time = models.CharField(max_length=100, null=True, blank=True)
    interests = models.CharField(max_length=200)
    remarks = models.TextField(blank=True, null=True)
    willingness_to_purchase = models.CharField(max_length=10, choices=[('yes', 'Yes'), ('no', 'No')], null=True, blank=True)
    willingness_to_share = models.CharField(max_length=10, choices=[('yes', 'Yes'), ('no', 'No')], null=True, blank=True)
    customer_satisfaction = models.CharField(max_length=3, choices=[('20', '20%'), ('50', '50%'), ('80', '80%'), ('100', '100%')], null=True, blank=True)
    claim_satisfaction = models.CharField(max_length=3, choices=[('20', '20%'), ('50', '50%'), ('80', '80%'), ('100', '100%')], null=True, blank=True)
    existing_company_name = models.CharField(max_length=200, null=True, blank=True)
    profile_photo = models.ImageField(upload_to='profile_photos/', null=True, blank=True) 
    added_from_campaign = models.BooleanField(default=False)  # Track if added via campaign card
    def _str_(self):
        return self.name
class Campaign(models.Model):
    
    campaign_name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    campaign_time = models.TimeField()
    campaign_date = models.DateField()
    profile_photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)
    agent = models.ManyToManyField(Agents, related_name="campaigns")
    clients = models.ManyToManyField('Client', related_name='campaigns')  # Adjust as needed
    def __str__(self):
        return self.campaign_name
class CampaignAgentClientLink(models.Model):
    campaign = models.ForeignKey('Campaign', on_delete=models.CASCADE, related_name='campaign_links')
    agent = models.ForeignKey('Agents', on_delete=models.CASCADE, related_name='agent_links')
    client = models.ForeignKey('Client', on_delete=models.CASCADE, related_name='client_links')
    added_at = models.DateTimeField(auto_now_add=True)  # Timestamp for when the entry was added

    def __str__(self):
        return f"{self.campaign.campaign_name} - {self.agent.name} - {self.client.name}"
    
    
from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    dob = models.DateField()
    age = models.IntegerField()

    def __str__(self):
        return self.user.username
