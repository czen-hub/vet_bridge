from django.urls import path
from . import views

# what is this - url patterns for the users app
# why - each url is connected to a view function we wrote in views.py
# when React calls these urls, Django knows which function to run

urlpatterns = [
    path('register/', views.register, name='register'),  # POST - create new user
    path('login/', views.login, name='login'),            # POST - log in existing user
    path('profile/', views.profile, name='profile'),      # GET - get current user info
]