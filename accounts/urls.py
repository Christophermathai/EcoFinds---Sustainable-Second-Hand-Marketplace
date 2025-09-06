from django.urls import path
from .views import SignUpView, ProfileUpdateView, DashboardView, CustomLoginView

app_name = 'accounts'

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('profile/', ProfileUpdateView.as_view(), name='profile-update'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
]