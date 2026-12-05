from django.urls import path
from .views import AddressListCreateView, AddressDetailView, CheckoutView, OrderListView, OrderDetailView

urlpatterns = [
    path("addresses/", AddressListCreateView.as_view(), name="address-list-create"),
    path("addresses/<int:address_id>/", AddressDetailView.as_view(), name="address-detail"),
    path("checkout/", CheckoutView.as_view(), name="checkout"),
    path("", OrderListView.as_view(), name="order-list"),
    path("<str:number>/", OrderDetailView.as_view(), name="order-detail"),
]
