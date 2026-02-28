from .models import Contact
from .models import NewsletterSubscriber
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Profile
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Product, Booking
import requests
from django.http import JsonResponse

def home(request):
    products = Product.objects.all()
    return render(request, 'accounts/home.html', {'products': products})

def terms(request):
    return render(request, 'accounts/terms.html')

def list(request):
    return render(request, 'accounts/Search.html')

def about(request):
    return render(request, 'accounts/about.html')

def creator(request):
    return render(request, 'accounts/creator.html')

def products(request):
    products = Product.objects.all()
    return render(request, 'accounts/products.html', {'products': products})

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        return redirect('contact')

    return render(request, 'accounts/contact.html')


def subscribe_newsletter(request):
    if request.method == "POST":
        email = request.POST.get("email")

        if NewsletterSubscriber.objects.filter(email=email).exists():
            messages.warning(request, "You are already subscribed!")
        else:
            NewsletterSubscriber.objects.create(email=email)

            send_mail(
                subject="Welcome to Farmer Price Portal 🌾",
                message=(
                    "Thank you for subscribing to Farmer Price Portal!\n\n"
                    "You will now receive:\n"
                    "- Daily farmer price updates\n"
                    "- Organic product offers\n"
                    "- Market trends\n\n"
                    "🌱 Supporting Farmers. Empowering India."
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False,
            )

            messages.success(request, "Subscription successful! Check your email.")

    return redirect('home')

def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        role = request.POST.get('role')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )

        Profile.objects.create(
            user=user,
            phone=phone,
            role=role
        )

        messages.success(request, "Account created successfully")
        return redirect('login')

    return render(request, 'accounts/signup.html')


def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid login credentials")
            return redirect('login')

    return render(request, 'accounts/login.html')


def user_logout(request):
    logout(request)
    return redirect('home')

@login_required(login_url='login')
def book_now(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        quantity = request.POST.get('quantity')
        address = request.POST.get('address')

        Booking.objects.create(
            user=request.user,
            product=product,
            quantity=quantity,
            address=address
        )

        messages.success(request, "Booking successful!")
        return redirect('home')

    return render(request, 'accounts/book_now.html', {'product': product})

def market_price_api(request):
    url = "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"
    params = {
        "api-key": "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070" +
      "?api-key=579b464db66ec23bdd000001cdc3b564546246a772a26393094f5645" +
      "&offset=0&limit=1000&format=json",
        "format": "json",
        "limit": 1000,
        "offset": 0
    }

    response = requests.get(url, params=params)
    return JsonResponse(response.json())