# urls.py
from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import CreateCheckoutSessionView
from django.views.generic import TemplateView 

urlpatterns = [
    path('create-checkout-session/', CreateCheckoutSessionView.as_view(), name='create-checkout-session'),
    path('success/', TemplateView.as_view(template_name="success.html"), name='success'),
    path('cancel/', TemplateView.as_view(template_name="cancel.html"), name='cancel'),
]
