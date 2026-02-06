"""
URL configuration for corebackend project.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('core.urls')),
    path('catalog/', include('catalog.urls')),
    path('sales/', include('sales.urls')),
]
