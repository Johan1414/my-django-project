from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def user_db_home(request):
    form = UserCreationForm()
    return render(request, 'user_db/registration.html', {'form': form})

def user_register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
    else:
        form = UserCreationForm()

    return render(request, 'user_db/user_profile.html', {'form': form})



def user_profile(request):
    return render(request, 'user_db/registration.html')