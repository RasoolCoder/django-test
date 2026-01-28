from django.urls import path

from . import views




app_name = 'account'
urlpatterns = [
    path('register/', views.ViewRegisterUser.as_view(), name='register'),
    path('login/', views.ViewLoginUser.as_view(), name='login'),
    path('logout/', views.ViewLogoutUser.as_view(), name='logout'),
    path('profile/', views.ViewProfileUser.as_view(), name='profile')
]
