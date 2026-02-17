from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('share/<str:code>/', views.share_result, name='share_result'),
    path('verify/', views.verify_code, name='verify_code'),
    path('access/<str:code>/', views.access_content, name='access_content'),
    path('download/<str:code>/', views.download_file, name='download_file'),
    path('local/', views.local_shares, name='local_shares'),
]
