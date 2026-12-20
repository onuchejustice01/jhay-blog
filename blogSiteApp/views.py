from django.views.decorators.cache import never_cache
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User, auth
from django.contrib import messages
from .models import Article
from django.db.models import Q


# Create your views here.
def index(request):
    articles = Article.objects.all().order_by('-date_published')

    login_greeting = request.session.pop('login_greeting', None)

    return render(request, 'index.html', {
        'articles': articles,
        'login_greeting': login_greeting
    })

def register(request):
    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password =request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password == confirm_password :
         if User.objects.filter(username = username).exists():
            messages.info(request, 'username already in use.')
            return redirect('register')
         elif User.objects.filter(email=email).exists():
            messages.info(request, 'email already in use.')
            return redirect('register')
         else:
            User.objects.create_user(username=username, email=email, password=password)
            return redirect('login')
        else:
           messages.info(request, 'password do not match.')
           return redirect('register')
    
    else:
        return render(request, 'register.html')

    

@never_cache
def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username, password=password)

        if user is not None:
            first_login = user.last_login is None

            auth.login(request, user)

            if first_login:
                request.session['login_greeting'] = f'Welcome, {user.username}.'
            else:
                request.session['login_greeting'] = f'Welcome back, {user.username}.'

            return redirect('/')

        else:
            messages.info(request, 'invalid credentials')
            return redirect('login')

    else:
        return render(request, 'login.html')


     
def logout(request):
  auth.logout(request)
  return redirect('/')

def article_details(request, slug):
    article = get_object_or_404(Article, slug=slug)

    return render(request, 'article_details.html', {
        'article': article
    })



def search(request):
    query = request.GET.get('q', '').strip()

    articles = Article.objects.none()

    if query:
        articles = Article.objects.filter(
    title__icontains=query
).order_by('-date_published')
    return render(request, 'search.html', {
        'articles': articles,
        'query': query
    })
