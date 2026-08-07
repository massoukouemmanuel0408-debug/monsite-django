from django.shortcuts import render , get_object_or_404
from .models import Article
from .forms import ContactForm
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.core.paginator import Paginator

# Create your views here.
def accueil(request):
    tous_les_articles = Article.objects.all().order_by('-date')
    paginator = Paginator(tous_les_articles, 3)
    page = request.GET.get('page')
    articles = paginator.get_page(page)
    context = {
        'prenom' : 'Emmanuel',
        'ville' : 'Pointe-Noire',
        'competences' : ['Python', 'HTMl', 'CSS', 'JavaScript', 'Django'],
        'articles' : articles
    }
    return render(request, 'monblog/accueil.html', context)

def apropos(request):
    return render(request, 'monblog/apropos.html')

def detail_article(request, id):
    article = get_object_or_404(Article, id=id)
    context = {
        'article': article
    }
    return render(request, 'monblog/detail.html', context)

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            nom = form.cleaned_data['nom']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            return render(request, 'monblog/merci.html', {'nom': nom})
    else:
        form = ContactForm()
    return render(request, 'monblog/contact.html', {'form': form})

def inscription(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/accounts/login/')
    else:
        form = UserCreationForm()
    
    return render(request, 'registration/inscription.html', {'form': form})