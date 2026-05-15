from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic.base import RedirectView

# Change the admin site header
admin.site.site_header = "Iottech Adminstration"

# Change the text in the browser tab
admin.site.site_title = "My Admin Portal"

urlpatterns = [
    path('', RedirectView.as_view(url='/admin/', permanent=False)),  # Redirect root to /admin/
    path('admin/', admin.site.urls),
    path('sop/', include('sop.urls')),
    path('api/', include('sop.api.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

