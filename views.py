from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import auth
from django.contrib import messages

def home(request):
    return render(request, 'notes/home.html')


def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        return redirect('login')

    return render(request, 'notes/signup.html')


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = auth.authenticate(username=username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid credentials")
            return redirect('login')

    return render(request, 'notes/login.html')


def logout(request):
    auth.logout(request)
    return redirect('home')

from .models import Note
from django.contrib.auth.decorators import login_required

# UPLOAD NOTE
@login_required
def upload_note(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        file = request.FILES.get('file')

        Note.objects.create(
            user=request.user,
            title=title,
            file=file
        )
        return redirect('explore')

    return render(request, 'notes/upload.html')


# EXPLORE PAGE
def explore(request):
    notes = Note.objects.all().order_by('-uploaded_at')
    return render(request, 'notes/explore.html', {'notes': notes})


# DELETE NOTE
@login_required
def delete_note(request, note_id):
    note = Note.objects.get(id=note_id)

    if note.user == request.user:
        note.delete()

    return redirect('explore')