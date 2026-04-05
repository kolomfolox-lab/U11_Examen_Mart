from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.conf import settings
from urllib.parse import urlencode
import requests


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('post:list')
    return render(request, 'login.html')


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(username=username, email=email, password=password)
            login(request, user)
            return redirect('post:list')
    return render(request, 'register.html')


def logout_view(request):
    logout(request)
    return redirect('post:list')


def google_redirect(request):
    params = {
        "client_id": settings.GOOGLE_CLIENT_ID,
        "redirect_uri": settings.GOOGLE_REDIRECT_URI,
        "response_type": "code",
        "scope": "openid email profile",
    }
    url = f"{settings.GOOGLE_AUTH_URL}?{urlencode(params)}"
    return redirect(url)


def google_callback(request):
    code = request.GET.get("code")

    token_data = requests.post(settings.GOOGLE_TOKEN_URL, data={
        "code": code,
        "client_id": settings.GOOGLE_CLIENT_ID,
        "client_secret": settings.GOOGLE_CLIENT_SECRET,
        "redirect_uri": settings.GOOGLE_REDIRECT_URI,
        "grant_type": "authorization_code",
    }).json()

    user_info = requests.get(
        settings.GOOGLE_USER_INFO_URL,
        headers={"Authorization": f"Bearer {token_data['access_token']}"}
    ).json()

    user, created = User.objects.get_or_create(
        email=user_info['email'],
        defaults={
            "username": user_info.get('email', '').split('@')[0],
            "first_name": user_info.get('given_name', ''),
        }
    )

    login(request, user)
    return redirect('post:list')


def second_google_redirect(request):
    params = {
        "client_id": settings.SECOND_GOOGLE_CLIENT_ID,
        "redirect_uri": settings.SECOND_GOOGLE_REDIRECT_URI,
        "response_type": "code",
        "scope": "openid email profile",
    }
    url = f"{settings.GOOGLE_AUTH_URL}?{urlencode(params)}"
    return redirect(url)


def second_google_callback(request):
    code = request.GET.get("code")

    token_data = requests.post(settings.GOOGLE_TOKEN_URL, data={
        "code": code,
        "client_id": settings.SECOND_GOOGLE_CLIENT_ID,
        "client_secret": settings.SECOND_GOOGLE_CLIENT_SECRET,
        "redirect_uri": settings.SECOND_GOOGLE_REDIRECT_URI,
        "grant_type": "authorization_code",
    }).json()

    user_info = requests.get(
        settings.GOOGLE_USER_INFO_URL,
        headers={"Authorization": f"Bearer {token_data['access_token']}"}
    ).json()

    user, created = User.objects.get_or_create(
        email=user_info['email'],
        defaults={
            "username": user_info.get('email', '').split('@')[0],
            "first_name": user_info.get('given_name', ''),
        }
    )

    login(request, user)
    return redirect('post:list')
