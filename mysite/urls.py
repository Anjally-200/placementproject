"""
URL configuration for mysite project.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    # Home page
    path('', include('Guest.urls')),

    # Admin panel
    path('admin/', admin.site.urls),

    # Apps
    path('users/', include('user.urls')),
    path('guest/', include('Guest.urls')),
    path('Admin/', include('Admin.urls')),
    path('logical/', include('logical.urls')),
    path('technical/', include('Technical.urls')),
    path('interview/', include(('Interview.urls', 'Interview'), namespace='Interview')),
    path('quiz/', include('myapp.urls')),
]

# Media files
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)