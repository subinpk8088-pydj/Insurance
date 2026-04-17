from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'home.html')
def admin_base(request):
    return render(request, 'admin_base.html')

def dashboard(request):
    return render(request, 'admin/dashboard.html')

def agent_dashboard(request):
    return render(request, 'agent/agent_dashboard.html')

def new_client(request):
    return render(request, 'agent/new_client.html')

def view_clients(request):
    return render(request, 'agent/view_clients.html')



def agent_campaigns(request):
    return render(request, 'agent/agent_campaigns.html')

def new_agent(request):
    return render(request, 'admin/new_agent.html')

def dashboard(request):
    return render(request, 'agent/dashboard.html')





def campaigns(request):
    return render(request, 'admin/campaigns.html')

def client_details(request):
    return render(request, 'admin/client_details.html')

def view_campaign(request):
    return render(request, 'admin/view_campaign.html')


from django.http import JsonResponse
from .models import Client  # Replace with your actual model       from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.contrib import messages
from .models import Agents
from .forms import AgentForm
import random
import string

from django.contrib.auth.models import User
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.urls import reverse
from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import AgentForm
from .models import Agents
import random
import string
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.mail import EmailMultiAlternatives
from django.shortcuts import render, redirect
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.urls import reverse
from django.conf import settings
from django.db import IntegrityError, transaction
from .forms import AgentForm
import logging

logger = logging.getLogger(__name__)

def generate_password():
    import random
    import string
    return ''.join(random.choices(string.ascii_letters + string.digits, k=8))

from django.utils.crypto import get_random_string

def generate_unique_username(name):
    """Generate a unique username based on the agent's name."""
    base_username = name.lower().replace(" ", "_")
    username = base_username
    while User.objects.filter(username=username).exists():
        username = f"{base_username}_{get_random_string(6)}"
    return username

def new_agent(request):
    if request.method == "POST":
        form = AgentForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                with transaction.atomic():
                    agent = form.save(commit=False)

                    # Generate a secure password
                    password = generate_password()

                    # Generate a unique username automatically
                    agent_name = agent.first_name or "agent"
                    username = generate_unique_username(agent_name)

                    # Create the user
                    user = User.objects.create_user(
                        username=username,
                        email=agent.email,
                        first_name=agent.first_name,
                        password=password
                    )
                    agent.user = user
                    agent.save()

                    # Prepare email content
                    context = {
                        'agent': agent,
                        'password': password,
                        'login_url': request.build_absolute_uri(reverse('login')),
                    }
                    subject = 'Welcome, New Agent!'
                    html_message = render_to_string('emails/agent_credentials.html', context)
                    plain_message = strip_tags(html_message)
                    recipient_list = [agent.email]

                    # Send the email
                    email_from = settings.EMAIL_HOST_USER
                    email = EmailMultiAlternatives(subject, plain_message, email_from, recipient_list)
                    email.attach_alternative(html_message, "text/html")
                    email.send()

                    messages.success(request, 'Agent added successfully! An email with the credentials has been sent.')
                    return redirect('view_agent')

            except IntegrityError as e:
                logger.error(f"IntegrityError: {e}")
                messages.error(request, "An error occurred while saving the agent. Please try again.")
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                messages.error(request, "An unexpected error occurred. Please contact the administrator.")

        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = AgentForm()

    return render(request, 'admin/new_agent.html', {'form': form})

from django.shortcuts import render, get_object_or_404
from .models import Agents

def dashboard(request):
    agent = get_object_or_404(Agents, user=request.user)  # Assuming each agent is linked to a user
    return render(request, 'agent/dashboard.html', {'agent': agent})





from django.shortcuts import get_object_or_404

def view_agent_profile(request, agent_id):
    agent = get_object_or_404(Agents, id=agent_id)
    return render(request, 'agent/view_agent_profile.html', {'agent': agent})



from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def check_unique_field(request):
    if request.method == "POST":
        data = json.loads(request.body)
        field = data.get("field")
        value = data.get("value")
        agent_id = data.get("agent_id", None)

        if field == "email":
            exists = Agents.objects.filter(user__email=value).exclude(id=agent_id).exists()
            if exists:
                return JsonResponse({"is_valid": False, "message": "This email is already in use."})
        elif field == "phone":
            exists = Agents.objects.filter(phone_number=value).exclude(id=agent_id).exists()
            if exists:
                return JsonResponse({"is_valid": False, "message": "This phone number is already in use."})

        return JsonResponse({"is_valid": True})
    return JsonResponse({"is_valid": False, "message": "Invalid request."}, status=400)

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Agents

def edit_agent_profile(request, agent_id):
    agent = get_object_or_404(Agents, id=agent_id)

    if request.method == 'POST':
        # Get form data
        first_name = request.POST.get('first_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        dob = request.POST.get('dob')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        designation = request.POST.get('designation')
        joining_date = request.POST.get('joining_date')
        salary = request.POST.get('salary')
        location = request.POST.get('location')
        profile_photo = request.FILES.get('profile_photo')  # Handle file upload

        # Validate inputs
        error_messages = []

        if Agents.objects.filter(user__email=email).exclude(id=agent.id).exists():
            error_messages.append("This email is already in use by another agent.")
        if Agents.objects.filter(user__username=username).exclude(id=agent.id).exists():
            error_messages.append("This username is already in use.")
        if Agents.objects.filter(phone_number=phone).exclude(id=agent.id).exists():
            error_messages.append("This phone number is already in use.")
        if len(phone) != 10 or not phone.isdigit():
            error_messages.append("Phone number must be 10 digits.")
        if not email.endswith('.com'):
            error_messages.append("Email must have a '.com' extension.")

        if error_messages:
            return render(request, 'agent/view_agent_profile.html', {
                'agent': agent,
                'errors': error_messages,
                'open_modal': True
            })

        # Update agent details
        agent.user.first_name = first_name
        agent.user.username = username
        agent.user.email = email
        agent.dob = dob
        agent.phone_number = phone
        agent.address = address
        agent.designation = designation
        agent.joining_date = joining_date
        agent.salary = salary
        agent.location = location

        # If a new profile photo is uploaded, update it
        if profile_photo:
            agent.profile_photo = profile_photo

        agent.user.save()
        agent.save()

        messages.success(request, "Profile updated successfully.")
        return redirect('edit_agent_profile', agent_id=agent.id)

    return render(request, 'agent/view_agent_profile.html', {'agent': agent})



from .forms import CampaignForm
from django.shortcuts import render
from .models import Agents

def view_agent(request):
    agents = Agents.objects.all()  # Get all agents from the model
    no_agents_message = 'No agents found.' if not agents.exists() else None  # Check if there are agents
    
    return render(request, 'admin/view_agent.html', {
        'agents': agents,
        'no_agents_message': no_agents_message  # Pass the message if no agents exist
    })

 
 
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CampaignForm

# views.py
# views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Campaign, Agents
from .forms import CampaignForm

# View for creating or adding a campaign
def campaigns(request):
    if request.method == 'POST':
        form = CampaignForm(request.POST, request.FILES)
        if form.is_valid():
            # Save the form with commit=False to handle many-to-many relationships
            campaign = form.save(commit=False)
            campaign.save()  # Save the main instance
            form.save_m2m()  # Save the many-to-many relationships (for agents)
            messages.success(request, 'Campaign added successfully!')
            return redirect('view_campaign')  # Redirect to view_campaign after saving
        else:
            messages.error(request, 'There was an error with your submission. Please check the form.')
    else:
        form = CampaignForm()

    return render(request, 'admin/campaigns.html', {'form': form})


def view_campaign(request):
    campaigns = Campaign.objects.prefetch_related('agent')  # Preload agent relationships
    context = {'campaigns': campaigns}
    return render(request, 'admin/view_campaign.html', context)
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import Campaign

def delete_campaign(request, id):
    campaign = get_object_or_404(Campaign, id=id)
    campaign.delete()
    messages.success(request, "Campaign deleted successfully.")
    return redirect('view_campaign')


from django.shortcuts import render, get_object_or_404
from .models import Campaign
from django.shortcuts import render
from .models import Campaign
from .forms import ClientForm
from django.db import IntegrityError



from django.shortcuts import render
from .models import Campaign

from django.shortcuts import render, get_object_or_404
from .models import Campaign
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404
from .models import Campaign, Agents
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Campaign, Agents

@login_required
def agent_campaigns(request):
    user = request.user
    try:
        agent = Agents.objects.get(user=user)
    except Agents.DoesNotExist:
        return render(request, 'agent/agent_campaigns.html', {'message': 'No agent profile found for this user.'})

    # Retrieve all campaigns associated with the agent
    campaigns = Campaign.objects.filter(agent=agent)

    # Check if there are no campaigns
    no_campaigns = not campaigns.exists()

    context = {
        'campaigns': campaigns,
        'agent': agent,
        'no_campaigns': no_campaigns,  # Pass flag for checking if there are no campaigns
        'message': 'No campaigns found.' if no_campaigns else None,
    }

    return render(request, 'agent/agent_campaigns.html', context)


from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.contrib import messages
from django.shortcuts import redirect, render

from django.shortcuts import render, get_object_or_404
from .models import Campaign, CampaignAgentClientLink

@login_required
@login_required
def new_client(request):
    agent = get_object_or_404(Agents, user=request.user)
    campaign = None

    # Check if a campaign is linked
    if 'campaign' in request.GET:
        campaign_id = request.GET.get('campaign')
        campaign = get_object_or_404(Campaign, id=campaign_id)

    if request.method == "POST":
        form = ClientForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                client = form.save(commit=False)
                client.agent = agent

                if campaign:
                    client.added_from_campaign = True
                    client.save()

                    # Link client, agent, and campaign
                    CampaignAgentClientLink.objects.create(
                        campaign=campaign,
                        agent=agent,
                        client=client
                    )
                else:
                    client.save()

                messages.success(request, 'Client added successfully.')
                return redirect('view_clients')
            except IntegrityError:
                messages.error(request, 'A client with this Aadhar card already exists.')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ClientForm()

    return render(request, 'agent/new_client.html', {'form': form, 'agent': agent, 'campaign': campaign})






@login_required
@login_required
def view_clients(request):
    agent = get_object_or_404(Agents, user=request.user)
    campaign_id = request.GET.get('campaign')

    if campaign_id:
        # Filter clients by the selected campaign
        campaign = get_object_or_404(Campaign, id=campaign_id)
        clients = Client.objects.filter(
            client_links__campaign=campaign,
            client_links__agent=agent
        ).distinct()
    else:
        # Show all clients for the agent
        clients = Client.objects.filter(agent=agent)

    no_clients = not clients.exists()
    return render(request, 'agent/view_clients.html', {
        'clients': clients,
        'agent': agent,
        'no_clients': no_clients,
        'campaign_id': campaign_id,
    })


from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, get_object_or_404
from .models import Campaign, Client

@staff_member_required
def admin_view_clients(request):
    campaign_id = request.GET.get('campaign')  # Get campaign ID from query parameter
    if campaign_id:
        # Filter clients by campaign
        campaign = get_object_or_404(Campaign, id=campaign_id)
        clients = Client.objects.filter(client_links__campaign=campaign).distinct()
    else:
        # Show all clients if no campaign is specified
        clients = Client.objects.all()

    return render(request, 'admin/clients_list.html', {  # Updated HTML file name
        'clients': clients,
        'campaign_id': campaign_id,
    })


from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import UserProfile
from .forms import UserProfileForm

def edit_profile(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=request.user.profile)
        if form.is_valid():
            form.save()
            return JsonResponse({'success': True, 'message': 'Profile updated successfully!'})
        else:
            return JsonResponse({'success': False, 'message': 'Form is not valid!'})
    else:
        form = UserProfileForm(instance=request.user.profile)
        return render(request, 'profile_edit.html', {'form': form})
    
    
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import Campaign


from django.shortcuts import get_object_or_404, redirect, render
from django.core.files.storage import default_storage
from .models import Campaign, Agents  # Ensure Agents model is imported

def edit_campaign(request, campaign_id):
    campaign = get_object_or_404(Campaign, id=campaign_id)
    agents = Agents.objects.all()  # Fetch all agents

    if request.method == 'POST':
        # Update campaign fields
        campaign.campaign_name = request.POST.get('campaign_name', campaign.campaign_name)
        campaign.location = request.POST.get('location', campaign.location)
        campaign.campaign_time = request.POST.get('campaign_time', campaign.campaign_time)
        campaign.campaign_date = request.POST.get('campaign_date', campaign.campaign_date)

        # Update agent field
        agent_id = request.POST.get('agent_id')
        if agent_id:
            try:
                agent = get_object_or_404(Agents, id=agent_id)
                campaign.agent = agent
            except Agents.DoesNotExist:
                pass  # Handle agent not found case if necessary

        # Handle image upload
        if 'profile_photo' in request.FILES:
            if campaign.profile_photo:
                old_image_path = campaign.profile_photo.path
                if default_storage.exists(old_image_path):
                    default_storage.delete(old_image_path)
            campaign.profile_photo = request.FILES['profile_photo']

        # Save the updated campaign
        campaign.save()
        return redirect('view_campaign')

    # Render the template for GET request
    return render(request, 'view_campaign.html', {
        'campaign': campaign,
        'agents': agents,  # Pass agents to the template
    })


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.shortcuts import get_object_or_404, redirect, render
from django.core.files.storage import default_storage
from .models import Agents
from django.shortcuts import render, get_object_or_404, redirect
from .models import Agents
from django.http import JsonResponse

def update_agent(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        agent_id = data.get('id')
        try:
            agent = Agents.objects.get(id=agent_id)
            agent.name = data.get('name')
            agent.role = data.get('role')
            agent.email = data.get('email')
            agent.dob = data.get('dob')
            agent.address = data.get('address')
            agent.joining_date = data.get('joining_date')
            agent.salary = float(data.get('salary'))
            agent.save()
            return JsonResponse({'success': True})
        except Agents.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Agent not found.'})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    return JsonResponse({'success': False, 'error': 'Invalid request.'})


from django.contrib.auth import authenticate, login as auth_login  # Ensure this import is present

from django.contrib import auth  # Import auth as a module
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib import auth  # Import auth as a module
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.shortcuts import redirect, render
from django.contrib import messages
from .models import Agents  # Assuming Agent is a model related to the agent's user profile
from django.contrib.auth.models import User

from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import User, Agents

def login_view(request):
    if request.method == 'POST':
        username_or_email = request.POST.get('username')
        password = request.POST.get('password')

        # Check if the user exists by email
        try:
            user = User.objects.get(email=username_or_email)
            username = user.username
        except User.DoesNotExist:
            try:
                # If no user is found by email, check for the username
                user = User.objects.get(username=username_or_email)
                username = user.username
            except User.DoesNotExist:
                messages.error(request, 'Invalid Username .')
                return render(request, 'login.html')

        # Authenticate the user with the username
        user = authenticate(request, username=username, password=password)

        if user is not None:
            if user.is_staff:
                login(request, user)
                return redirect('admin_dashboard')
            elif Agents.objects.filter(user=user).exists():  # Check if the user is an agent
                login(request, user)
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid credentials for this role.')
        else:
            messages.error(request, 'Invalid Username or Password.')

    return render(request, 'login.html')



from django.http import JsonResponse
from .models import Client  # Replace with your actual model

def validate_phone(request):
    if request.method == 'POST':
        import json
        data = json.loads(request.body)
        phone = data.get('phone')
        exists = Client.objects.filter(phone=phone).exists()
        return JsonResponse({'exists': exists})
    return JsonResponse({'error': 'Invalid request method'}, status=400)

from django.shortcuts import render, get_object_or_404
from .models import Agents

def agent_profile(request):
    # Check if the user is logged in and if they have an associated agent profile
    if request.user.is_authenticated:
        try:
            agent = Agents.objects.get(user=request.user)
            return render(request, 'agent/agent_profile.html', {'agent': agent})
        except Agents.DoesNotExist:
            return render(request, 'agent/agent_profile.html', {'message': 'Profile not found.'})
    else:
        return render(request, 'login.html', {'message': 'Please log in to view your profile.'})
from django.http import JsonResponse



from django.shortcuts import get_object_or_404, redirect
from django.core.files.storage import default_storage

def save_profile(request):
    if request.method == 'POST':
        # Ensure the user is linked to an agent profile
        agent = get_object_or_404(Agents, user=request.user)

        # Update other fields
        agent.email = request.POST.get('email', agent.email)
        agent.dob = request.POST.get('dob', agent.dob)
        agent.address = request.POST.get('address', agent.address)
        agent.joining_date = request.POST.get('joining_date', agent.joining_date)
        agent.salary = request.POST.get('salary', agent.salary)
        agent.location = request.POST.get('location', agent.location)
        agent.phone_number = request.POST.get('phone_number', agent.phone_number)

        # Handle profile photo upload
        if 'profile_photo' in request.FILES:
            # Delete the old image if a new one is uploaded
            if agent.profile_photo:
                old_image_path = agent.profile_photo.path
                if default_storage.exists(old_image_path):
                    default_storage.delete(old_image_path)

            # Save the new image
            agent.profile_photo = request.FILES['profile_photo']

        # Save the updated agent profile
        agent.save()

        return redirect('agent_profile')  # Redirect to the agent profile page after saving
    else:
        return redirect('agent_profile')  # Redirect if not a POST request


from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.core.files.storage import default_storage
from .models import Agents
from datetime import datetime

def edit_agent(request, agent_id):
    agent = get_object_or_404(Agents, id=agent_id)
    
    if request.method == 'POST':
        # Update agent details from the form data
        agent.first_name = request.POST.get('first_name', agent.first_name)
        agent.phone_number = request.POST.get('phone_number', agent.phone_number)
        agent.designation = request.POST.get('designation', agent.designation)
        agent.location = request.POST.get('location', agent.location)
        agent.email = request.POST.get('email', agent.email)
        agent.address = request.POST.get('address', agent.address)

        # Handle Date of Birth and Joining Date
        # Ensure that the date input is properly converted
        dob = request.POST.get('date_of_birth')
        joining_date = request.POST.get('joining_date')

        if dob:
            try:
                agent.date_of_birth = datetime.strptime(dob, '%Y-%m-%d').date()
            except ValueError:
                messages.error(request, "Invalid Date of Birth format. Please use YYYY-MM-DD.")
        
        if joining_date:
            try:
                agent.joining_date = datetime.strptime(joining_date, '%Y-%m-%d').date()
            except ValueError:
                messages.error(request, "Invalid Joining Date format. Please use YYYY-MM-DD.")
        
        # Handle profile photo upload
        if 'profile_photo' in request.FILES:
            profile_photo = request.FILES['profile_photo']
            if agent.profile_photo:
                default_storage.delete(agent.profile_photo.path)  # Delete old photo
            agent.profile_photo = profile_photo
        
        # Save the updated agent details
        agent.save()
        
        # Display success message
        messages.success(request, "Agent details updated successfully!")
        
        # Redirect to the view agent page
        return redirect('view_agent')  # Replace with your actual URL name
    
    # If not POST request, simply redirect to the view page
    return redirect('view_agent')  # You can also return an error message if needed

from django.contrib.auth.decorators import login_required

from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import Agents

def delete_agent(request, agent_id):
    if request.method == 'POST':
        agent = get_object_or_404(Agents, id=agent_id)
        agent.delete()
        messages.success(request, "Agent deleted successfully.")
    else:
        messages.error(request, "Invalid request method.")
    return redirect('view_agent')  # Replace 'view_agent' with the correct URL name
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import Campaign

def delete_agent(request, id):
    agent = get_object_or_404(Agents, id=id)
    agent.delete()
    messages.success(request, "agent deleted successfully.")
    return redirect('view_agent')  # Update to the name of your view campaign URL pattern

from django.http import JsonResponse
from django.contrib.auth.models import User

def validate_username(request):
    username = request.GET.get('username', None)
    data = {
        'is_taken': User.objects.filter(username=username).exists()
    }
    return JsonResponse(data)
from django.http import JsonResponse
from django.contrib.auth.models import User

def validate_email(request):
    if request.method == "POST":
        import json
        data = json.loads(request.body)
        email = data.get("email", "")
        exists = User.objects.filter(email=email).exists()
        return JsonResponse({"exists": exists})
from django.http import JsonResponse
from .models import Agents  # Update with your model name

def validate_phone_number(request):
    if request.method == "POST":
        import json
        data = json.loads(request.body)
        phone_number = data.get("phone_number", "")

        is_taken = Agents.objects.filter(phone_number=phone_number).exists()

        return JsonResponse({"is_taken": is_taken})
    return JsonResponse({"error": "Invalid request"}, status=400)


from django.shortcuts import render, get_object_or_404
from .models import Agents, Client

# views.py
from django.shortcuts import render, get_object_or_404
from .models import Agents, Client

def agent_clients(request, agent_id):
    agent = get_object_or_404(Agents, id=agent_id)
    # Fetch clients assigned to the specific agent
    clients = Client.objects.filter(agent=agent)

    return render(request, 'admin/agent_clients.html', {
        'agent': agent,
        'clients': clients,
    })

from django.contrib import admin
from .models import Client, Agents

class HasAgentFilter(admin.SimpleListFilter):
    title = 'Agent Assignment'
    parameter_name = 'agent_assigned'

    def lookups(self, request, model_admin):
        return [
            ('yes', 'Assigned'),
            ('no', 'Unassigned'),
        ]

    def queryset(self, request, queryset):
        if self.value() == 'yes':
            return queryset.filter(agent__isnull=False)
        if self.value() == 'no':
            return queryset.filter(agent__isnull=True)
        return queryset

class ClientAdmin(admin.ModelAdmin):
    list_filter = (HasAgentFilter,)

    def get_queryset(self, request):
        # Filter the queryset based on the logged-in user's assigned agent
        queryset = super().get_queryset(request)
        if not request.user.is_superuser:  # You can add a condition for user permissions here
            agent = Agents.objects.filter(user=request.user).first()
            if agent:
                queryset = queryset.filter(agent=agent)
        return queryset

admin.site.register(Client, ClientAdmin)



from django.http import JsonResponse
from .models import Agents

def validate_phone(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        phone = data.get('value')
        exists = Agents.objects.filter(phone_number=phone).exists()
        return JsonResponse({'exists': exists})

def validate_email(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        email = data.get('value')
        exists = Agents.objects.filter(email=email).exists()
        return JsonResponse({'exists': exists})
# views.py
from django.http import JsonResponse
from .models import Agents

def check_email(request):
    email = request.GET.get('email')
    if Agents.objects.filter(email=email).exists():
        return JsonResponse({'exists': True})
    else:
        return JsonResponse({'exists': False})


from django.shortcuts import render

def adminbase(request):
    return render(request, 'admin/adminbase.html')
# Home page view
def admin_dashboard(request):
    return render(request, 'admin/admin_dashboard.html')



from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from .models import Client

def edit_client(request, client_id):
    client = get_object_or_404(Client, id=client_id)

    if request.method == 'POST':
        client.name = request.POST.get('name')
        client.email = request.POST.get('email')
        client.phone = request.POST.get('phone')
        client.dob = request.POST.get('dob')
        client.address = request.POST.get('address')
        client.profession = request.POST.get('profession')
        client.qualification = request.POST.get('qualification')
        client.annual_income = request.POST.get('annual_income')
        client.aadhar_card = request.POST.get('aadhar_card')
        client.pan_card = request.POST.get('pan_card')

        # Update profile photo if a new one is uploaded
        if 'profile_photo' in request.FILES:
            client.profile_photo = request.FILES['profile_photo']

        try:
            client.save()
            messages.success(request, f"Client '{client.name}' updated successfully.")
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")
        
        return redirect('view_clients')  # Redirect to the client list or desired page

    return render(request, 'view_clients.html', {'client': client})


from django.http import JsonResponse
from .models import Client

def validate_name(request):
    name = request.GET.get('name', '').strip()
    client_id = request.GET.get('client_id', None)  # Pass client_id for exclusion when editing
    if not name:
        return JsonResponse({'error': 'Name cannot be empty.'}, status=400)
    
    # Exclude the current client if editing
    existing_client = Client.objects.filter(name=name)
    if client_id:
        existing_client = existing_client.exclude(id=client_id)

    if existing_client.exists():
        return JsonResponse({'exists': True})
    return JsonResponse({'exists': False})


# views.py
from django.shortcuts import render, get_object_or_404
from .models import Agents, Client

def agent_clients(request, agent_id):
    agent = get_object_or_404(Agents, id=agent_id)
    # Fetch clients assigned to the specific agent
    clients = Client.objects.filter(agent=agent)

    return render(request, 'admin/agent_clients.html', {
        'agent': agent,
        'clients': clients,
    })


from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from .models import Client

def delete_client(request, client_id):
    if request.method == "POST":
        client = get_object_or_404(Client, id=client_id)
        client.delete()
        messages.success(request, f"Client '{client.name}' has been deleted successfully.")
    return redirect('view_clients')  # Redirect to the client list page or another appropriate page




from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.shortcuts import render, redirect
from django.contrib import messages

@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            # Keep the user logged in after password change
            update_session_auth_hash(request, user)
            messages.success(request, 'Your password has been changed successfully.')
            return redirect('dashboard')  # Redirect to the agent dashboard or desired page
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PasswordChangeForm(user=request.user)

    # Render the form for the modal
    return render(request, 'agent/changepassword.html', {'form': form})



from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from app.models import Agents  # Import your Agent model if necessary

def password_change(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        
        if form.is_valid():
            user = form.save()  # Save the new password
            update_session_auth_hash(request, user)  # Keep the user logged in after password change
            messages.success(request, 'Your password has been successfully updated!')
            return redirect('login')  # Redirect after success (adjust URL as necessary)
        else:
            messages.error(request, 'Please correct the errors above.')
            # Fetch agent profile if required for rendering context
            agent = get_object_or_404(Agents, user=request.user)
            return render(
                request, 
                'agent/view_agent_profile.html', 
                {'form': form, 'modal_open': True, 'agent': agent}
            )  # Include agent for template rendering context
    else:
        form = PasswordChangeForm(request.user)  # Instantiate a blank form for GET requests
        
        # Fetch agent profile for rendering context
        agent = get_object_or_404(Agents, user=request.user)
        return render(
            request, 
            'agent/view_agent_profile.html', 
            {'form': form, 'modal_open': False, 'agent': agent}
        )



from django.http import JsonResponse
from .models import Client
import json

# views.py

from django.http import JsonResponse
from .models import Client

def validate_client_uniqueness(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        field = list(data.keys())[0]
        value = data[field]
        
        # Check if the value already exists in the database
        if field == 'email':
            exists = Client.objects.filter(email=value).exclude(id=request.POST.get('client_id')).exists()
            message = "Email already exists"
        elif field == 'phone':
            exists = Client.objects.filter(phone=value).exclude(id=request.POST.get('client_id')).exists()
            message = "Phone number already exists"
        elif field == 'aadhar_card':
            exists = Client.objects.filter(aadhar_card=value).exclude(id=request.POST.get('client_id')).exists()
            message = "Aadhar card already exists"
        elif field == 'pan_card':
            exists = Client.objects.filter(pan_card=value).exclude(id=request.POST.get('client_id')).exists()
            message = "PAN card already exists"
        
        # Return response based on uniqueness check
        if exists:
            return JsonResponse({"is_valid": False, "message": message})
        else:
            return JsonResponse({"is_valid": True, "message": ""})




from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Client
import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Client
import json

@csrf_exempt
def check_existing_email(request):
    if request.method == "POST":
        data = json.loads(request.body)
        email = data.get('email')

        # Check if email exists in the database
        exists = Client.objects.filter(email=email).exists()

        return JsonResponse({'exists': exists})

@csrf_exempt
def check_existing_phone(request):
    if request.method == "POST":
        data = json.loads(request.body)
        phone = data.get('phone')

        # Check if phone number exists in the database
        exists = Client.objects.filter(phone=phone).exists()

        return JsonResponse({'exists': exists})

@csrf_exempt
def check_existing_aadhar(request):
    if request.method == "POST":
        data = json.loads(request.body)
        aadhar = data.get('aadhar')

        # Check if Aadhar card exists in the database
        exists = Client.objects.filter(aadhar_card=aadhar).exists()

        return JsonResponse({'exists': exists})

@csrf_exempt
def check_existing_pan(request):
    if request.method == "POST":
        data = json.loads(request.body)
        pan = data.get('pan')

        # Check if PAN card exists in the database
        exists = Client.objects.filter(pan_card=pan).exists()

        return JsonResponse({'exists': exists})
