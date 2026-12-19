
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.views.decorators.http import require_POST


def admin_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:

            login(request, user)

            return redirect('dashboard')

        else:
            messages.error(
                request,
                'Invalid username or password!'
            )

    return render(request, 'accounts/login.html')


@require_POST
def admin_logout(request):

    logout(request)

    return redirect('login')
