from django.contrib import admin
from .models import Job, Application

# what is admin.site.register - tells Django admin panel to show this model
# why - so we can view, add, edit and delete jobs and applications from the admin panel
# useful for testing without needing React built yet

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    # what columns to show in the list view
    list_display = ['title', 'company', 'location', 'status', 'employer', 'created_at']
    # what fields to filter by on the right side
    list_filter = ['status', 'created_at']
    # what fields to search by
    search_fields = ['title', 'company', 'location']

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['veteran', 'job', 'status', 'applied_at']
    list_filter = ['status', 'applied_at']
    search_fields = ['veteran__username', 'job__title']