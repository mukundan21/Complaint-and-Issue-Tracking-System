from django.urls import path
from .views import dashboard, create_complaint

urlpatterns = [
    path('dashboard/', dashboard),
    path('create/', create_complaint),
]
