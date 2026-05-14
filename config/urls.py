from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include('pybo.api_urls')),
    path('api-auth/', include('rest_framework.urls')),  # Browsable API 로그인
]