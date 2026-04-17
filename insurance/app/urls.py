from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
 
 path('', views.home, name='home'),
 path('login/', views.login_view, name='login'),
 path('admin-base/', views.adminbase, name='adminbase'),
     path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),

 path('view-agent/', views.view_agent, name='view_agent'),
 path('campaigns/', views.campaigns, name='campaigns'),
  path('view_campaign/', views.view_campaign, name='view_campaign'),
   path('edit-agent/<int:agent_id>/', views.edit_agent, name='edit_agent'),
 path('delete_agent/<int:id>/', views.delete_agent, name='delete_agent'),
  path('client_details', views.client_details, name='client_details'),
   path('delete_campaign/<int:id>/', views.delete_campaign, name='delete_campaign'),
 path('campaigns/edit/<int:campaign_id>/',views. edit_campaign, name='edit_campaign'),
 
  path('dashboard/', views.agent_dashboard, name='dashboard'),  # Ensure this is correct
   path('validate-phone/', views.validate_phone, name='validate-phone'),
      path('agent_profile', views.agent_profile, name='agent_profile'),
        path('save_profile/',views. save_profile, name='save_profile'),    # URL for the save profile action
    path('edit-agent/<int:agent_id>/', views.edit_agent, name='edit_agent'),
 path('delete_agent/<int:id>/', views.delete_agent, name='delete_agent'),
path('new_client', views.new_client, name='new_client'),
path('view_clients', views.view_clients, name='view_clients'),








path('', views.home, name='home'),
   path('new_agent', views.new_agent, name='new_agent'),
    path('view_agent', views.view_agent, name='view_agent'),
    path('view_campaign', views.view_campaign, name='view_campaign'),
     path('campaigns', views.campaigns, name='campaigns'),
     path('dashboard', views.dashboard, name='dashboard'),
     path('agent_dashboard', views.agent_dashboard, name='agent_dashboard'),
     path('client_details', views.client_details, name='client_details'),
     path('new_client', views.new_client, name='new_client'),
     path('view_clients', views.view_clients, name='view_clients'),
  
path('agent/campaigns/',views. agent_campaigns, name='agent_campaigns'),
    path('delete_campaign/<int:id>/', views.delete_campaign, name='delete_campaign'),
 path('campaigns/edit/<int:campaign_id>/',views. edit_campaign, name='edit_campaign'),
   path('update_agent/', views.update_agent, name='update_agent'),
    path('login', views.login_view, name='login'),
    path('validate-phone/', views.validate_phone, name='validate-phone'),
      path('agent_profile', views.agent_profile, name='agent_profile'),
        path('save_profile/',views. save_profile, name='save_profile'),    # URL for the save profile action
    path('edit-agent/<int:agent_id>/', views.edit_agent, name='edit_agent'),
 path('delete_agent/<int:id>/', views.delete_agent, name='delete_agent'),
     path('validate-username/', views.validate_username, name='validate_username'),
      path('validate-email/', views.validate_email, name='validate_email'),  
  path("validate-phone-number/", views.validate_phone_number, name="validate_phone_number"),
path('agent/<int:agent_id>/clients/', views.agent_clients, name='agent_clients'),
 path('validate-phone/', views.validate_phone, name='validate_phone'),
    path('validate-email/', views.validate_email, name='validate_email'),
       path('check-email/', views.check_email, name='check_email'),
       path('agent-view-profile/<int:agent_id>/', views.view_agent_profile, name='view_agent_profile'),
        path('agent/<int:agent_id>/edit/', views.edit_agent_profile, name='edit_agent_profile'),
       path('check-unique-field/', views.check_unique_field, name='check_unique_field'),
       path('client/edit/<int:client_id>/', views.edit_client, name='edit_client'),
       path('agent/<int:agent_id>/clients/', views.agent_clients, name='agent_clients'),
        path('validate-name/', views.validate_name, name='validate_name'),
        path('delete-client/<int:client_id>/', views.delete_client, name='delete_client'),
        path('change-password/', views.change_password, name='change_password'),
        path('password_change/', views.password_change, name='password_change'),
         path('validate-client-uniqueness/', views.validate_client_uniqueness, name='validate_client_uniqueness'),
         path('check_existing_email/', views.check_existing_email, name='check_existing_email'),
    path('check_existing_phone/', views.check_existing_phone, name='check_existing_phone'),
    path('check_existing_aadhar/', views.check_existing_aadhar, name='check_existing_aadhar'),
    path('check_existing_pan/', views.check_existing_pan, name='check_existing_pan'),
    path('admin-view-clients/', views.admin_view_clients, name='admin_view_clients'),
]


 
