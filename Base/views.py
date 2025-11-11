from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from django.conf import settings
import random
from Base import models
from Base.models import Contact

from Base.models import Contact, EmailOTP
from Base.forms import EmailForm, OTPForm
# Create your views here.

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        number = request.POST.get('number')
        content = request.POST.get('content')

        # Basic validation
        if not (1 < len(name) < 30):
            messages.error(request, 'Name length should be between 2 and 30 characters')
            return render(request, 'home.html')
        if not (3 < len(email) < 30):
            messages.error(request, 'Invalid email')
            return render(request, 'home.html')
        if not (11 < len(number) < 15):
            messages.error(request, 'Invalid phone number')
            return render(request, 'home.html')

        # Save data
        Contact.objects.create(name=name, email=email, number=number, content=content)
        messages.success(request, 'Thank you for contacting me! Your message has been saved.')

    return render(request, 'home.html')

@csrf_exempt  # disable CSRF for API testing in Postman
def send_otp(request):
    if request.method == 'POST':
        email = request.POST.get('email')

        if not email:
            return JsonResponse({'error': 'Email is required'}, status=400)

        # Generate random 6-digit OTP
        otp = str(random.randint(100000, 999999))

        # Save or update OTP record
        EmailOTP.objects.update_or_create(email=email, defaults={'otp': otp})

        # Send OTP via email
        send_mail(
            subject='Your OTP Code',
            message=f'Your OTP code is {otp}. It will expire in 5 minutes.',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False,
        )

        return JsonResponse({'message': 'OTP sent successfully to your email'}, status=200)

    return JsonResponse({'error': 'Invalid request method'}, status=405)


# ✅ NEW: Verify OTP
@csrf_exempt
def verify_otp(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        otp = request.POST.get('otp')

        if not email or not otp:
            return JsonResponse({'error': 'Email and OTP are required'}, status=400)

        try:
            record = EmailOTP.objects.get(email=email)
            if record.otp == otp:
                return JsonResponse({'message': 'OTP verified successfully!'}, status=200)
            else:
                return JsonResponse({'error': 'Invalid OTP'}, status=400)
        except EmailOTP.DoesNotExist:
            return JsonResponse({'error': 'Email not found'}, status=404)

    return JsonResponse({'error': 'Invalid request method'}, status=405)
