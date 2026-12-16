from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout




def register(request):

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        error = None
        if not username or  not password:
            error = f'All fields are required'
        elif password!=password2:
            error = f'Passwords doesnt match'
        elif User.objects.filter(username=username).exists():
            error = f'This username is already taken'

        if error:
            return render(request, 'accounts/register.html', {'error': error})

        user = User.objects.create_user(username=username, password=password2)
        return redirect('login')
    
    return render(request, 'accounts/register.html')       



def login_view(request):
    if request.method == 'POST':
            username = request.POST.get('username', '').strip()
            password = request.POST.get('password', '')

            user = authenticate(request, username=username, password=password)

            if not user:
                 return render(request, 'accounts/login.html', {'error': "Wrong password or username"})

            login(request, user)
            return redirect('list_movie')

    return render(request, 'accounts/login.html')



def logout_view(request):
    if request.method=='POST':
        logout(request)
        return redirect('login')
    