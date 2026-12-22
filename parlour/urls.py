from django.urls import path
from . import views

app_name = "parlour"

urlpatterns = [

    path("", views.home, name="home"),
    path("services/", views.services, name="services"),
    path("", views.home, name="home"),
    path(
        "booking/",
        views.booking,
        name="booking"
    ),

    path(
        "booking-success/",
        views.booking_success,
        name="booking_success"
    ),

    path(
        "contact/",
        views.contact,
        name="contact"
    ),

    path(
        "services/<int:pk>/",
        views.services_detail,
        name="services_detail"
    ),
    
    path("register/", views.register, name="register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("profile/", views.profile, name="profile"),
    path(
    "cancel-booking/<int:booking_id>/",
    views.cancel_booking,
    name="cancel_booking",
),
    

]