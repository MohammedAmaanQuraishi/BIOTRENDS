from django.contrib import admin
from django.urls import path, include
from apps.api import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home),              # ✅ THIS IS REQUIRED (frontend)
    path('api/', include('apps.api.urls')),
]