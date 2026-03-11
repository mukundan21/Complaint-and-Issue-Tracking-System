from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from complaints.views import UserLoginView
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', UserLoginView.as_view()),
    path(
    'logout/', LogoutView.as_view(next_page='/login/'), name='logout'
),
    path('', lambda request: redirect('/dashboard/')),  # 👈 FIX
    path('', include('complaints.urls')),
]
