from django.contrib import admin

# Register your models here.
from django.utils.html import format_html

from .models import (
    Services,
    Gallery,
    Testimonial,
    Booking,
    Contact
)
# ==========================
# Service
# ==========================

@admin.register(Services)
class ServiceAdmin(admin.ModelAdmin):

    list_display = (
        "image_preview",
        "name",
        "price",
        "duration",
        "rating",
        "active",
    )

    list_filter = (
        "active",
    )

    search_fields = (
        "name",
    )

    list_editable = (
        "price",
        "active",
    )

    ordering = (
        "name",
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="60" height="60" style="border-radius:10px;object-fit:cover;">',
                obj.image.url
            )
        return "No Image"

    image_preview.short_description = "Image"

# ==========================
# Gallery
# ==========================

@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):

    list_display = (
        "preview",
        "title",
        "created_at",
    )

    search_fields = (
        "title",
    )

    ordering = (
        "-created_at",
    )

    def preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="60" height="60" style="border-radius:10px;object-fit:cover;">',
                obj.image.url
            )
        return "No Image"

    preview.short_description = "Preview"


# ==========================
# Testimonial
# ==========================

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):

    list_display = (
        "photo",
        "customer_name",
        "profession",
        "rating",
    )

    search_fields = (
        "customer_name",
        "profession",
    )

    list_filter = (
        "rating",
    )

    def photo(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="60" height="60" style="border-radius:50%;object-fit:cover;">',
                obj.image.url
            )
        return "No Image"

    photo.short_description = "Photo"


# ==========================
# Booking
# ==========================

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "phone",
        "email",
        "services",
        "booking_date",
        "booking_time",
        "status",
    )

    list_filter = (
        "status",
        "booking_date",
    )

    search_fields = (
        "name",
        "phone",
        "email",
        "services_name",
    )

    list_editable = (
        "status",
    )

    ordering = (
        "-booking_date",
    )


# ==========================
# Contact
# ==========================

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "email",
        "subject",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "subject",
    )

    ordering = (
        "-created_at",
    )
    