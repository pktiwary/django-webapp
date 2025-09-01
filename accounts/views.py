from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login as auth_login
from django.contrib import messages
from django import forms

# ...existing code...
# Edit note view
from django.shortcuts import render
@login_required
def edit_note(request, note_id):
	note = get_object_or_404(Note, id=note_id, user=request.user)
	if request.method == 'POST':
		form = NoteForm(request.POST, instance=note)
		if form.is_valid():
			form.save()
			return redirect('home')
	else:
		form = NoteForm(instance=note)
	return render(request, 'edit_note.html', {'form': form, 'note': note})
from django.contrib.auth import logout as auth_logout

# Logout view
from django.shortcuts import redirect
def logout_view(request):
	auth_logout(request)
	return redirect('login')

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
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm, NoteForm
from .models import Note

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

# Home view showing notes
@login_required
def home(request):
	notes = Note.objects.filter(user=request.user).order_by('-created_at')
	return render(request, 'home.html', {'notes': notes})

# Create note view
@login_required
def create_note(request):
	if request.method == 'POST':
		form = NoteForm(request.POST)
		if form.is_valid():
			note = form.save(commit=False)
			note.user = request.user
			note.save()
			return redirect('home')
	else:
		form = NoteForm()
	return render(request, 'create_note.html', {'form': form})

# Delete note view
from django.shortcuts import get_object_or_404, redirect
@login_required
def delete_note(request, note_id):
	note = get_object_or_404(Note, id=note_id, user=request.user)
	note.delete()
	return redirect('home')
