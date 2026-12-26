from django.urls import path
from . import views

urlpatterns = [
    path('preferences/', views.preferences, name='notification_preferences'),
    path('save-job/<int:job_id>/', views.save_job, name='save_job'),
    path('email/subscribe/', views.email_subscribe, name='email_subscribe'),
    path('email/confirm/<str:token>/', views.email_confirm, name='email_confirm'),
    path('email/unsubscribe/<str:token>/', views.email_unsubscribe, name='email_unsubscribe'),
]
