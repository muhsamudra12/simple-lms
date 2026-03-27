from django.contrib import admin
from django.urls import path

urlpatterns = [
    # Ganti 'admin.site.max' menjadi 'admin.site.urls'
    path('admin/', admin.site.urls),
]