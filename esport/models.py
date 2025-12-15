from django.db import models
from django.utils import timezone


class Game(models.Model):
    """Représente un jeu vidéo (Fortnite, LoL, Valorant)"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    neon_color = models.CharField(max_length=7, default='#00f0ff')  # Couleur néon pour le theme
    icon_class = models.CharField(max_length=50, default='fa-gamepad')
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Player(models.Model):
    """Représente un joueur de l'équipe"""
    ROLE_CHOICES = [
        ('captain', 'Capitaine'),
        ('player', 'Joueur'),
        ('substitute', 'Remplaçant'),
        ('coach', 'Coach'),
    ]
    
    gamertag = models.CharField(max_length=50)
    real_name = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='player')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='players')
    bio = models.TextField(blank=True)
    avatar_url = models.CharField(max_length=255, default='https://ui-avatars.com/api/?size=300&background=random')
    joined_date = models.DateField(default=timezone.now)
    
    class Meta:
        ordering = ['game', '-role', 'gamertag']
    
    def __str__(self):
        return f"{self.gamertag} ({self.game.name})"


class News(models.Model):
    """Représente une actualité de l'équipe"""
    title = models.CharField(max_length=200)
    content = models.TextField()
    published_date = models.DateTimeField(default=timezone.now)
    author = models.CharField(max_length=100, default='Test Breakers Staff')
    game = models.ForeignKey(Game, on_delete=models.SET_NULL, null=True, blank=True, related_name='news')
    thumbnail = models.CharField(max_length=255, default='https://picsum.photos/800/400')
    
    class Meta:
        ordering = ['-published_date']
        verbose_name_plural = 'News'
    
    def __str__(self):
        return self.title


class Match(models.Model):
    """Représente un match passé ou à venir"""
    STATUS_CHOICES = [
        ('upcoming', 'À venir'),
        ('live', 'En cours'),
        ('finished', 'Terminé'),
    ]
    
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='matches')
    opponent = models.CharField(max_length=100)
    match_date = models.DateTimeField()
    score_us = models.IntegerField(null=True, blank=True)
    score_them = models.IntegerField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    tournament = models.CharField(max_length=200, blank=True)
    
    class Meta:
        ordering = ['-match_date']
        verbose_name_plural = 'Matches'
    
    def __str__(self):
        return f"Test Breakers vs {self.opponent} - {self.game.name}"
    
    @property
    def result(self):
        """Retourne le résultat du match"""
        if self.status != 'finished' or self.score_us is None:
            return None
        if self.score_us > self.score_them:
            return 'victory'
        elif self.score_us < self.score_them:
            return 'defeat'
        else:
            return 'draw'
