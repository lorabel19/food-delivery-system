from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),  # Google login routes
    path('', include('restaurant.urls')),  # frontend served at root
]
