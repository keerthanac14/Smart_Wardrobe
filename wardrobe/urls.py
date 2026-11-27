from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    
    path("clothes/", views.clothing_list, name="clothing_list"),

    path("clothes/add/", views.clothing_create, name="clothing_create"),

    path(
        "clothes/edit/<int:pk>/",
        views.clothing_update,
        name="clothing_update"
    ),

    path(
        "clothes/delete/<int:pk>/",
        views.clothing_delete,
        name="clothing_delete"
    ),
    
    path('signup/', views.signup_view, name='signup'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),
    
    path('profile/', views.profile_view, name='profile'),

]


