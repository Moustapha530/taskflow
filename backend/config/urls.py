from django.urls import path, include

urlpatterns = [
    path('api/auth/', include('apps.authentication.api.urls')),
    path('api/', include('apps.tasks.urls')),
    path('api/users', include('apps.users.api.urls'))
]
