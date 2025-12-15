from django.shortcuts import render, get_object_or_404
from django.contrib import messages
from .models import Game, Player, News, Match


def home(request):
    """Page d'accueil avec présentation de l'équipe"""
    games = Game.objects.all()
    latest_news = News.objects.all()[:3]
    upcoming_matches = Match.objects.filter(status__in=['upcoming', 'live'])[:3]
    
    context = {
        'games': games,
        'latest_news': latest_news,
        'upcoming_matches': upcoming_matches,
    }
    return render(request, 'esport/home.html', context)


def game_detail(request, slug):
    """Page de détail d'un jeu avec son roster"""
    game = get_object_or_404(Game, slug=slug)
    players = Player.objects.filter(game=game)
    recent_matches = Match.objects.filter(game=game)[:5]
    
    context = {
        'game': game,
        'players': players,
        'recent_matches': recent_matches,
    }
    return render(request, 'esport/game_detail.html', context)


def news_list(request):
    """Liste de toutes les actualités"""
    news = News.objects.all()
    games = Game.objects.all()
    
    context = {
        'news': news,
        'games': games,
    }
    return render(request, 'esport/news_list.html', context)


def matches(request):
    """Page avec tous les matches"""
    all_matches = Match.objects.all()
    games = Game.objects.all()
    
    context = {
        'matches': all_matches,
        'games': games,
    }
    return render(request, 'esport/matches.html', context)


def contact(request):
    """Page de contact avec formulaire"""
    if request.method == 'POST':
        # Bug: Message de succès même si formulaire vide
        messages.success(request, 'Votre message a été envoyé avec succès !')
        return render(request, 'esport/contact.html')
    
    return render(request, 'esport/contact.html')
