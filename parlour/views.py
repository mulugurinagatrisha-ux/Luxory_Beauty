from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.core.mail import send_mail
from django.conf import settings
from .models import (
    Services,
    Gallery,
    Testimonial,
    Booking,
    Contact
)

from .forms import (
    BookingForm,
    ContactForm,
    RegisterForm
)

def home(request):

    services = Services.objects.filter(active=True)

    gallery = Gallery.objects.all().order_by("-id")

    testimonials = Testimonial.objects.all().order_by("-id")

    context = {

        "services": services,

        "gallery": gallery,

        "testimonials": testimonials,

        "booking_form": BookingForm(),

        "contact_form": ContactForm(),

    }

    return render(

        request,

        "index.html",

        context

    )
def booking(request):

    if request.method == "POST":

        form = BookingForm(request.POST)
        if form.is_valid():

            booking = form.save(commit=False)
        
            if request.user.is_authenticated:
                booking.user = request.user
                booking.email = request.user.email
        
            booking.save()
            send_mail(
    "Beauty Parlour Booking Confirmation",
    f"""
Hi {booking.name},

Your booking has been received successfully.

Service : {booking.services.name}
Date    : {booking.booking_date}
Time    : {booking.booking_time}

We will contact you soon.

Thank you for choosing Beauty Parlour.
""",
    settings.DEFAULT_FROM_EMAIL,
    [booking.email],
    fail_silently=False,
)
 
        
            messages.success(
                request,
                "Booking submitted successfully."
            )
        
            return redirect("parlour:booking_success")
        

    else:

        form = BookingForm()

    return render(

        request,

        "booking.html",

        {

            "form": form

        }

    )    
def booking_success(request):

    return render(

        request,

        "booking_success.html"

    )  
def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()
            send_mail(
                "Thank You for Contacting Us",
                f"""
            Hi {contact.name},
        
            Thank you for contacting Beauty Parlour.    
            We have received your message and will reply as soon as possible.
            Regards,
            Beauty Parlour Team
            """,
                settings.DEFAULT_FROM_EMAIL,
                [contact.email],
                fail_silently=False,
            )

            messages.success(

                request,

                "Message sent successfully."

            )

            return redirect("parlour:home")

    return redirect("parlour:home")     
def services(request):
    services = Services.objects.filter(active=True)

    return render(
        request,
        "services.html",
        {
            "services": services
        }
    )
def services_detail(request, pk):

    service = get_object_or_404(
        Services,
        pk=pk
    )

    return render(
        request,
        "services_detail.html",
        {
            "service": service
        }
    )
def register(request):

    if request.user.is_authenticated:
        return redirect("parlour:home")

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(
                request,
                "Registration completed successfully."
            )

            return redirect("parlour:login")

    else:

        form = RegisterForm()

    return render(
        request,
        "register.html",
        {
            "form": form
        }
    )    
def user_login(request):

    if request.user.is_authenticated:
        return redirect("parlour:home")

    if request.method == "POST":

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            username = form.cleaned_data.get("username")

            password = form.cleaned_data.get("password")

            user = authenticate(
                username=username,
                password=password
            )

            if user:

                login(request, user)

                messages.success(
                    request,
                    "Login Successful."
                )

                return redirect("parlour:home")

    else:

        form = AuthenticationForm()

    return render(
        request,
        "login.html",
        {
            "form": form
        }
    )    
@login_required
def user_logout(request):

    logout(request)

    messages.success(
        request,
        "Logged out successfully."
    )

    return redirect("parlour:login")    
@login_required
def profile(request):

    bookings = Booking.objects.filter(
        user=request.user
    ).order_by("-booking_date")

    context = {

        "bookings": bookings,

        "total_bookings": bookings.count(),

        "pending": bookings.filter(status="Pending").count(),

        "confirmed": bookings.filter(status="Confirmed").count(),

        "completed": bookings.filter(status="Completed").count(),

        "cancelled": bookings.filter(status="Cancelled").count(),

    }

    return render(
        request,
        "profile.html",
        context
    )
@login_required
def cancel_booking(request, booking_id):

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        user=request.user
    )

    booking.status = "Cancelled"

    booking.save()

    messages.success(
        request,
        "Booking Cancelled Successfully."
    )

    return redirect("parlour:profile")  

  