from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('generate/', views.generate_offer, name='generate_offer'),
    path('offer/<uuid:unique_id>/', views.view_offer, name='view_offer'),
    path('report/', views.report_fraud, name='report_fraud'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('verify/', views.verify_offer_page, name='verify_offer'),
]
