from django.urls import path
from .views import RepairRequestCreateView, RepairTrackView

urlpatterns = [
    path("requests/", RepairRequestCreateView.as_view(), name="repair-create"),
    path("track/<str:tracking_code>/", RepairTrackView.as_view(), name="repair-track"),
]
