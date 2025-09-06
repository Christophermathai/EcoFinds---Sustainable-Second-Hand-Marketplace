from django.urls import path
from .views import (
    LandingPageView,
    ListingListView,
    ListingDetailView,
    ListingCreateView,
    ListingUpdateView,
    ListingDeleteView,
    cart_detail,
    add_to_cart,
    remove_from_cart,
    checkout,
)

app_name = 'marketplace'

urlpatterns = [
    path('', LandingPageView.as_view(), name='landing-page'),
    path('listings/', ListingListView.as_view(), name='listing-list'),
    path('listing/new/', ListingCreateView.as_view(), name='listing-create'),
    path('listing/<slug:slug>/', ListingDetailView.as_view(), name='listing-detail'),
    path('listing/<slug:slug>/edit/', ListingUpdateView.as_view(), name='listing-update'),
    path('listing/<slug:slug>/delete/', ListingDeleteView.as_view(), name='listing-delete'),
    path('cart/', cart_detail, name='cart-detail'),
    path('cart/add/<int:listing_id>/', add_to_cart, name='add-to-cart'),
    path('cart/remove/<int:listing_id>/', remove_from_cart, name='remove-from-cart'),
    path('checkout/', checkout, name='checkout'),
]