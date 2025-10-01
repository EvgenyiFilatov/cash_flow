from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('', include('money_admin.urls')),
    path('admin/', admin.site.urls),
    
]
