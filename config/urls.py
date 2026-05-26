from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('admin/', admin.site.urls),
    path('common/', include('common.urls')),                  # 추가
    path('api/v1/', include('pybo.api_urls')),
    path('api/v1/token/', obtain_auth_token),                 # 추가 — Token 발급
    path('api-auth/', include('rest_framework.urls')),
]