from rest_framework import generics
from rest_framework.permissions import AllowAny
from rest_framework.throttling import AnonRateThrottle
from .models import RepairRequest
from .serializers import RepairCreateSerializer, RepairTrackSerializer

class RepairCreateThrottle(AnonRateThrottle):
    scope = "repair_create"

class RepairRequestCreateView(generics.CreateAPIView):
    queryset = RepairRequest.objects.all()
    serializer_class = RepairCreateSerializer
    permission_classes = [AllowAny]
    throttle_classes = [RepairCreateThrottle]

    def perform_create(self, serializer):
        repair = serializer.save()
        from .models import RepairStatusEvent
        RepairStatusEvent.objects.create(repair=repair, to_status=repair.status, note="درخواست از وب‌سایت ثبت شد.")

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        repair = self.get_queryset().latest("created_at")
        response.data = {
            "message": "درخواست تعمیر با موفقیت ثبت شد.",
            "tracking_code": repair.tracking_code,
            "status": repair.status,
        }
        return response

class RepairTrackView(generics.RetrieveAPIView):
    serializer_class = RepairTrackSerializer
    permission_classes = [AllowAny]
    lookup_field = "tracking_code"
    lookup_url_kwarg = "tracking_code"

    def get_queryset(self):
        return RepairRequest.objects.all()
