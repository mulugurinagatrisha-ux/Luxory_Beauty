from django import forms
from datetime import date, datetime
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm

from .models import Booking, Contact
class RegisterForm(forms.ModelForm):

    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Enter Password"
        })
    )

    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Confirm Password"
        })
    )

    class Meta:
        model = User

        fields = [
            "first_name",
            "username",
            "email",
        ]

        labels = {
            "first_name": "Full Name",
            "username": "Username",
            "email": "Email Address",
        }

        widgets = {
            "first_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Full Name"
            }),
            "username": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Choose a Username"
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Email Address"
            }),
        }

    def clean(self):
        cleaned = super().clean()

        if cleaned.get("password1") != cleaned.get("password2"):
            raise forms.ValidationError("Passwords do not match.")

        return cleaned
    def clean_username(self):
        username = self.cleaned_data["username"]
    
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError(
                "Username already exists."
            )
    
        return username

    def save(self, commit=True):
        user = User.objects.create_user(
            username=self.cleaned_data["username"],
            first_name=self.cleaned_data["first_name"],
            email=self.cleaned_data["email"],
            password=self.cleaned_data["password1"],
        )
        return user
class BookingForm(forms.ModelForm):

    booking_date = forms.DateField(
        widget=forms.DateInput(
            attrs={
                "type": "date",
                "class": "form-control"
            }
        )
    )

    booking_time = forms.TimeField(
        widget=forms.TimeInput(
            attrs={
                "type": "time",
                "class": "form-control"
            }
        )
    )

    class Meta:
        model = Booking

        fields = [
            "name",
            "phone",
            "email",
            "services",
            "booking_date",
            "booking_time",
            "message"
        ]

        widgets = {

            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Full Name"
            }),

            "phone": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Mobile Number"
            }),

            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Enter Email"
            }),

            "services": forms.Select(attrs={
                "class": "form-select"
            }),

            "message": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
                "placeholder": "Write Your Message"
            }),

        }
    def clean_booking_date(self):

        booking_date = self.cleaned_data["booking_date"]
    
        if booking_date < date.today():
    
            raise forms.ValidationError(
                "Past dates are not allowed."
            )
    
        return booking_date
    def clean_booking_time(self):

        booking_time = self.cleaned_data["booking_time"]
    
        start = datetime.strptime(
            "09:00",
            "%H:%M"
        ).time()
    
        end = datetime.strptime(
            "20:00",
            "%H:%M"
        ).time()
    
        if booking_time < start or booking_time > end:
    
            raise forms.ValidationError(
                "Booking time should be between 9 AM and 8 PM."
            )
    
        return booking_time
    def clean(self):

        cleaned = super().clean()
    
        booking_date = cleaned.get("booking_date")
    
        booking_time = cleaned.get("booking_time")
    
        services = cleaned.get("services")
    
        if booking_date and booking_time and services:
    
            exists = Booking.objects.filter(
    
                services=services,
    
                booking_date=booking_date,
    
                booking_time=booking_time
    
            ).exists()
    
            if exists:
    
                raise forms.ValidationError(
    
                    "Selected slot is already booked."
    
                )
    
        return cleaned
    def clean_phone(self):

        phone = self.cleaned_data["phone"]

        if len(phone) != 10:
            raise forms.ValidationError(
                "Phone number must contain exactly 10 digits."
            )

        if not phone.isdigit():
            raise forms.ValidationError(
                "Phone number should contain only digits."
            )

        return phone
    def clean_email(self):
        email = self.cleaned_data["email"]
    
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                "Email already registered."
            )
    
        return email


class ContactForm(forms.ModelForm):

    class Meta:

        model = Contact

        fields = [
            "name",
            "email",
            "subject",
            "message"
        ]

        widgets = {

            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Your Name"
            }),

            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Email Address"
            }),

            "subject": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Subject"
            }),

            "message": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 6,
                "placeholder": "Write Your Message"
            }),

        }