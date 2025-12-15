from .models import Game


def games_processor(request):
    """Context processor pour rendre les jeux disponibles dans tous les templates"""
    return {
        'games': Game.objects.all()
    }
