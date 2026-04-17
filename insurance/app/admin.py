from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Agents

@admin.register(Agents)
class AgentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'username', 'email', 'designation', 'joining_date')
    search_fields = ('first_name', 'username', 'email')

