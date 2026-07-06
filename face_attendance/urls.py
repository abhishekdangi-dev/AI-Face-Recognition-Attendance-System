from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# --------------------------------------------------
# Admin Panel Customization
# --------------------------------------------------

admin.site.site_header = "Face Recognition Attendance Admin"

admin.site.site_title = "Attendance System"

admin.site.index_title = "Admin Dashboard"

# --------------------------------------------------
# URL Patterns
# --------------------------------------------------

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", include("recognition.urls")),
]

# --------------------------------------------------
# Media Files
# --------------------------------------------------

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )