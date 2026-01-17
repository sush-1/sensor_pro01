from django.urls import path
from iball.views import HomeView,UserRegistrationView,UserLoginView
urlpatterns = [
    path('home/',HomeView.as_view(),name="home"),
    path('signup/',UserRegistrationView.as_view(),name="signup"),
    path('login/',UserLoginView.as_view(),name="login"),
    
]