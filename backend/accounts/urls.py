from django.urls import path
from .views import RegisterView, PhoneTokenView, ProfileView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("token/", PhoneTokenView.as_view(), name="token"),
    path("me/", ProfileView.as_view(), name="profile"),
]
