from django.urls import path

from .api.views import UserDetailView

urlpatterns = [
    path('<uuid:pk>', UserDetailView.as_view(), name='user_detail')
]