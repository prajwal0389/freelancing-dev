from django.urls import path
from . import views

app_name = 'profiles'

urlpatterns = [
    path('', views.profile_list, name='profile_list'),
    path('create/', views.create_profile, name='create_profile'),
    path('edit/', views.edit_profile, name='edit_profile'),
    path('<int:profile_id>/', views.profile_detail, name='profile_detail'),
    path('search/', views.search_profiles, name='search_profiles'),
]
