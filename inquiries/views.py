
from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect
from django.urls import reverse

from .models import Inquiry


def contact(request):
    if request.method != "POST":
        return redirect(f"{reverse('home')}#contact")

    # Simple spam trap: genuine visitors should leave this field empty.
    if request.POST.get("website"):
        return redirect(f"{reverse('home')}#contact")

    full_name = request.POST.get("full_name", "").strip()
    business_email = request.POST.get("business_email", "").strip()
    phone = request.POST.get("phone", "").strip()
    company_name = request.POST.get("company_name", "").strip()
    service = request.POST.get("service", "").strip()
    message = request.POST.get("message", "").strip()

    valid_services = dict(Inquiry.SERVICE_CHOICES)

    if not all([full_name, business_email, phone, service, message]):
        messages.error(request, "Please complete all required fields.")
        return redirect(f"{reverse('home')}#contact")

    if service not in valid_services:
        messages.error(request, "Please select a valid service.")
        return redirect(f"{reverse('home')}#contact")

    inquiry = Inquiry.objects.create(
        full_name=full_name,
        business_email=business_email,
        phone=phone,
        company_name=company_name,
        service=service,
        message=message,
    )

    subject = f"New BlueDesk IT enquiry #{inquiry.pk}"

    email_message = f"""
A new enquiry has been submitted through the BlueDesk IT website.

Name: {full_name}
Business email: {business_email}
Phone: {phone}
Company: {company_name or "Not provided"}
Service: {service}

Message:
{message}

Enquiry reference: #{inquiry.pk}
"""

    try:
        send_mail(
            subject=subject,
            message=email_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.CONTACT_RECIPIENT_EMAIL],
            fail_silently=False,
        )
        messages.success(
            request,
            "Thank you! Your enquiry has been received. We'll be in touch shortly."
        )
    except Exception:
        # Keep the enquiry even if the email service is temporarily unavailable.
        messages.warning(
            request,
            "Your enquiry has been saved, but our email notification could not be sent. We'll still follow up."
        )

    return redirect(f"{reverse('home')}#contact")
