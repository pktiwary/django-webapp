# ...existing imports...
from django.contrib.auth import authenticate, login as auth_login
from django.contrib import messages
from django import forms

# ...existing code...

class LoginForm(forms.Form):
	username = forms.CharField(max_length=150)
	password = forms.CharField(widget=forms.PasswordInput)

def login_view(request):
	if request.method == 'POST':
		form = LoginForm(request.POST)
		if form.is_valid():
			username = form.cleaned_data['username']
			password = form.cleaned_data['password']
			user = authenticate(request, username=username, password=password)
			if user is not None:
				auth_login(request, user)
				return redirect('home')
			else:
				messages.error(request, 'Invalid username or password.')
	else:
		form = LoginForm()
	return render(request, 'accounts/login.html', {'form': form})

from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignUpForm

# Create your views here.

def signup(request):
	if request.method == 'POST':
		form = SignUpForm(request.POST)
		if form.is_valid():
			user = form.save()
			login(request, user)
			return redirect('home')
	else:
		form = SignUpForm()
	return render(request, 'accounts/signup.html', {'form': form})
