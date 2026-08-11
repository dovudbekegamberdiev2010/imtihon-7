from django.urls import path
from core import views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('register' , views.RegisterAPIView.as_view() , name = 'register'),
    path('login', TokenObtainPairView.as_view(), name='login'),
    path('refresh', TokenRefreshView.as_view(), name='refresh'),
    path('retsept' , views.RetseptListCreateAPIView.as_view() , name = 'retsept'),
    path('retsept/<int:pk>' , views.RetseptRetrieveUpdateDestroyAPIView.as_view() , name = 'retsept')

]