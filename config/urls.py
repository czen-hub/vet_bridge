from django.contrib import admin
from django.urls import path, include

# what is this - the main url file for the whole project
# why - this is the entry point, it routes requests to the right app
# think of it like a reception desk that directs visitors to the right department

urlpatterns = [
    path('admin/', admin.site.urls),  # Django admin panel

    # all users urls will start with api/users/
    # example: api/users/register/ or api/users/login/
    path('api/users/', include('users.urls')),
]