from django.urls import path
from .views import WishlistListView, WishlistToggleView, WishlistRemoveView

urlpatterns = [
    path("", WishlistListView.as_view(), name="wishlist-list"),
    path("toggle/", WishlistToggleView.as_view(), name="wishlist-toggle"),
    path("<int:item_id>/", WishlistRemoveView.as_view(), name="wishlist-remove"),
]
