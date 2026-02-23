from django.urls import path
from .views import *

urlpatterns = [
    path("", home, name='home'),
    path("category/<int:category_id>/", service_by_category, name='service_by_category'),
    path("service/<int:pk>/", service_detail, name='service_detail'),
    path("mechanic/<int:pk>/", mechanic_detail, name='mechanic_detail'),
    path('create_service/', create_service, name='create_service'),
    path('create_category/', create_category, name='create_category'),
    path('create_mechanic/', create_mechanic, name='create_mechanic'),
    path('category/<int:pk>/update/', update_category, name='update_category'),
    path('category/<int:pk>/delete/', delete_category, name='delete_category'),
    path('mechanic/<int:pk>/update/', update_mechanic, name='update_mechanic'),
    path('mechanic/<int:pk>/delete/', delete_mechanic, name='delete_mechanic'),
    path('service/<int:pk>/update/', update_service, name='update_service'),
    path('service/<int:pk>/delete/', delete_service, name='delete_service'),
]